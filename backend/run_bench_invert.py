import time
import numpy as np
import os
from algorithms import process_sequential, process_parallel

def main():
    print(">>> Incepere script benchmarking INVERT...")
    img_array = np.random.randint(0, 256, (2160, 3840, 3), dtype=np.uint8)
    algo = "invert"
    
    print(">>> Warm-up...")
    _ = process_sequential(img_array[:100, :100, :], algo)
    
    print(">>> Rulare secventiala (1 Thread)...")
    start_t = time.time()
    _ = process_sequential(img_array, algo)
    seq_time = time.time() - start_t
    print(f"Timp secvential (T1): {seq_time:.4f} secunde")
    
    workers_list = [1, 2, 4, 8, 16]
    par_times = []
    
    for w in workers_list:
        print(f">>> Rulare paralela cu {w} worker(s)...")
        start_t = time.time()
        _ = process_parallel(img_array, algo, num_processes=w)
        t = time.time() - start_t
        par_times.append(t)
        print(f"    Timp ({w} processes): {t:.4f} secunde")
        
    speedups = [seq_time / t for t in par_times]
    efficiencies = [(s / w) * 100 for s, w in zip(speedups, workers_list)]
    
    print("\n--- VALORI PENTRU TABEL INVERT ---")
    print(f"Secvential: {seq_time:.4f}s")
    for w, t, s, e in zip(workers_list, par_times, speedups, efficiencies):
        print(f"Workers: {w} | Timp: {t:.4f}s | Speedup: {s:.4f}x | Eficienta: {e:.2f}%")

if __name__ == "__main__":
    main()
