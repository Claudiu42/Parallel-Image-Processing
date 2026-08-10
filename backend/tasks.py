import time
from celery_worker import celery_app
import os
import json
from PIL import Image
import numpy as np
from algorithms import process_sequential, process_parallel, process_parallel_with_pool

@celery_app.task(bind=True)
def process_image_task(self, file_path: str, operations: list, mode: str):
    # functia de task Celery pt procesare imagini
    # primim lista de operatii de la frontend
    # mod de executie: secvential/paralel/compare
    if not os.path.exists(file_path):
        return {"status": "error", "message": f"File not found: {file_path}"}
    
    try:
        # incarcam imaginea si o convertim in array Numpy
        img = Image.open(file_path).convert('RGB')
        img_array = np.array(img)
        
        results = {}
        
        filename = os.path.basename(file_path)
        processed_dir = os.path.join(os.path.dirname(file_path), "processed")
        os.makedirs(processed_dir, exist_ok=True)
        
        def run_sequence(img_arr, ops, is_parallel):
            start_time = time.time()
            current_arr = img_arr.copy()
            
            if is_parallel:
                import multiprocessing as mp
                with mp.Pool(processes=4) as pool:
                    for op in ops:
                        op_name = op.get("name") if isinstance(op, dict) else op
                        params = op.get("params", {}) if isinstance(op, dict) else {}
                        current_arr = process_parallel_with_pool(pool, current_arr, op_name, params=params)
            else:
                for op in ops:
                    op_name = op.get("name") if isinstance(op, dict) else op
                    params = op.get("params", {}) if isinstance(op, dict) else {}
                    current_arr = process_sequential(current_arr, op_name, params=params)
                    
            end_time = time.time()
            return current_arr, end_time - start_time
        
        final_array = img_array
        
        if mode in ["sequential", "compare"]:
            seq_arr, seq_time = run_sequence(img_array, operations, False)
            results["sequential_time"] = round(seq_time, 4)
            final_array = seq_arr
            
        if mode in ["parallel", "compare"]:
            par_arr, par_time = run_sequence(img_array, operations, True)
            results["parallel_time"] = round(par_time, 4)
            final_array = par_arr
            
        if mode == "compare":
            # calculam metricile de performanta paralela (Speedup si Eficienta)
            # impartim la 4 considerand numarul de workeri activi din Celery
            speedup = results["sequential_time"] / (results["parallel_time"] + 0.0001)
            efficiency = speedup / 4.0
            results["speedup"] = round(speedup, 2)
            results["efficiency"] = round(efficiency, 2)
            
        # salvam poza modificata ca sa o poata lua React-ul
        out_img = Image.fromarray(final_array)
        output_path = os.path.join(processed_dir, f"{mode}_{filename}")
        out_img.save(output_path)
        
        return {
            "status": "success",
            "message": f"Processed using {mode} mode",
            "metrics": results,
            "original": file_path,
            "processed": output_path
        }
        
    except Exception as e:
        return {"status": "error", "message": str(e)}
