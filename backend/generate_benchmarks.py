import time
import numpy as np
import os
from algorithms import process_sequential, process_parallel, ALGORITHMS

def main():
    print(">>> Incepere script benchmarking complet (Fara Plotare)...")
    
    print(">>> Generare imagine sintetica 4K (3840x2160 RGB)...")
    img_array = np.random.randint(0, 256, (2160, 3840, 3), dtype=np.uint8)
    
    # Incalzire (Warm-up)
    print(">>> Warm-up...")
    _ = process_sequential(img_array[:100, :100, :], "sobel_edge")
    
    algorithms_to_test = ["invert", "brightness", "grayscale", "gaussian_blur", "sobel_edge"]
    algo_names_display = ["Invert", "Brightness", "Grayscale", "Gaussian Blur", "Sobel Edge"]
    
    seq_times = []
    par_times = []
    speedups = []
    
    num_workers = 8 # Punctul optim demonstrat anterior
    
    for algo in algorithms_to_test:
        print(f"\n--- Testare Algoritm: {algo.upper()} ---")
        
        # Secvential
        start_t = time.time()
        _ = process_sequential(img_array, algo)
        t_seq = time.time() - start_t
        seq_times.append(t_seq)
        print(f"Timp Secvential: {t_seq:.4f}s")
        
        # Paralel (8 workers)
        start_t = time.time()
        _ = process_parallel(img_array, algo, num_processes=num_workers)
        t_par = time.time() - start_t
        par_times.append(t_par)
        print(f"Timp Paralel ({num_workers} workers): {t_par:.4f}s")
        
        speedup = t_seq / t_par if t_par > 0 else 0
        speedups.append(speedup)
        print(f"Speedup: {speedup:.2f}x")

    print("\n>>> REZULTATE FINALE <<<")
    for i, name in enumerate(algo_names_display):
        print(f"{name}: Seq={seq_times[i]:.4f}s, Par={par_times[i]:.4f}s, Speedup={speedups[i]:.2f}x")

if __name__ == "__main__":
    main()
