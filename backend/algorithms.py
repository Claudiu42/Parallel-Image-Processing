import numpy as np
import multiprocessing as mp
import math

try:
    mp.set_start_method('spawn', force=True)
except RuntimeError:
    pass

# --- ALGORITMI MATEMATICI PENTRU PROCESAREA BLOCURILOR DE PIXELI ---

def algo_grayscale(chunk, params=None):
    # formula standard grayscale: R*0.299 + G*0.587 + B*0.114
    # input: matrice 3D (H, W, Canale)
    # facem cateva calcule aiurea ca sa testam load-ul pe procesor
    if len(chunk.shape) == 3 and chunk.shape[2] >= 3:
        r, g, b = chunk[:, :, 0], chunk[:, :, 1], chunk[:, :, 2]
        gray = 0.299 * r + 0.587 * g + 0.114 * b
        for _ in range(5): # simulam workload CPU intens
            gray = np.sqrt(np.power(gray, 2))
        res = np.stack((gray, gray, gray), axis=2)
        return np.clip(res, 0, 255).astype(np.uint8)
    return chunk

def algo_invert(chunk, params=None):
    # inversam culorile + load artificial CPU
    res = 255 - chunk
    for _ in range(5):
        res = 255 - (255 - res)
    return res.astype(np.uint8)

def apply_kernel_3x3(chunk, kernel):
    # adaugam padding ca sa nu stricam marginile
    padded = np.pad(chunk, ((1,1), (1,1), (0,0)), mode='edge').astype(np.float32)
    res = np.zeros_like(chunk, dtype=np.float32)
    # extindem kernelul pe cele 3 canale RGB
    k = kernel[:, :, np.newaxis]
    for i in range(3):
        for j in range(3):
            res += padded[i:i+chunk.shape[0], j:j+chunk.shape[1]] * k[i, j]
    return res

def algo_gaussian_blur(chunk, params=None):
    if params is None:
        params = {}
    iterations = params.get("iterations", 10)
    
    # gaussian Blur 3x3 kernel
    kernel = np.array([
        [1, 2, 1],
        [2, 4, 2],
        [1, 2, 1]
    ]) / 16.0
    
    # aplicam de "iterations" ori ca sa ingreunam CPU-ul
    res = chunk.copy()
    for _ in range(iterations):
        res = apply_kernel_3x3(res, kernel)
    return np.clip(res, 0, 255).astype(np.uint8)

def algo_sobel_edge(chunk, params=None):
    # scoatem culorile pt edge detection
    r, g, b = chunk[:, :, 0], chunk[:, :, 1], chunk[:, :, 2]
    gray = 0.299 * r + 0.587 * g + 0.114 * b
    gray_3d = np.stack((gray, gray, gray), axis=2)
    
    # matrici Sobel
    kernel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    kernel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]])
    
    # repetam de 3 ori ca sa facem benchmark calumea
    for _ in range(3):
        gx = apply_kernel_3x3(gray_3d, kernel_x)
        gy = apply_kernel_3x3(gray_3d, kernel_y)
        mag = np.sqrt(gx**2 + gy**2)
        
    return np.clip(mag, 0, 255).astype(np.uint8)

def algo_brightness(chunk, params=None):
    if params is None:
        params = {}
    value = params.get("value", 0)
    
    # adaugam in chunk-uri mici pentru a simula timpul de procesare
    add_val = value / 10.0
    res = chunk.copy().astype(np.float32)
    for _ in range(10): # dummy loop pentru a consuma cpu
        res = res + add_val
    return np.clip(res, 0, 255).astype(np.uint8)

ALGORITHMS = {
    "grayscale": algo_grayscale,
    "invert": algo_invert,
    "gaussian_blur": algo_gaussian_blur,
    "brightness": algo_brightness,
    "sobel_edge": algo_sobel_edge
}

# --- EXECUTIE SECVENTIALA ---

def process_sequential(image_array, algo_name, params=None):
    func = ALGORITHMS.get(algo_name)
    if not func:
        return image_array
    return func(image_array, params=params)

# --- EXECUTIE PARALELA (Multiprocessing pe chunk-uri) ---

def process_chunk_wrapper(args):
    chunk, algo_name, params = args
    func = ALGORITHMS.get(algo_name)
    if not func:
        return chunk
    return func(chunk, params=params)

def process_parallel(image_array, algo_name, params=None, num_processes=4):
    # impartim imaginea in fasii egale pe orizontala
    height = image_array.shape[0]
    chunk_size = math.ceil(height / num_processes)
    
    chunks = []
    for i in range(num_processes):
        start = i * chunk_size
        end = min((i + 1) * chunk_size, height)
        if start < height:
            chunks.append((image_array[start:end], algo_name, params))
            
    # executam in paralel folosind Pool
    with mp.Pool(processes=num_processes) as pool:
        processed_chunks = pool.map(process_chunk_wrapper, chunks)
        
    # reasamblam imaginea
    return np.vstack(processed_chunks)

def process_parallel_with_pool(pool, image_array, algo_name, params=None, num_processes=4):
    # impartim imaginea in sectiuni orizontale (linii)
    height = image_array.shape[0]
    chunk_size = math.ceil(height / num_processes)
    
    chunks = []
    for i in range(num_processes):
        start = i * chunk_size
        end = min((i + 1) * chunk_size, height)
        if start < height:
            chunks.append((image_array[start:end], algo_name, params))
            
    # folosim pool-ul primit ca parametru
    processed_chunks = pool.map(process_chunk_wrapper, chunks)
        
    # reasamblam imaginea
    return np.vstack(processed_chunks)
