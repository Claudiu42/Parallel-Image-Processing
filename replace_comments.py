import re

with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    text = f.read()

replacements = [
    (
        "    # Executie scrisa in C/C++ prin SciPy\n    filtered_image = ndimage.convolve(image_matrix, sobel_kernel_x, mode='reflect')",
        "    # apelam C/C++ nativ din SciPy pt performanta\n    filtered_image = ndimage.convolve(image_matrix, sobel_kernel_x, mode='reflect')"
    ),
    (
        "    # Evitarea blocajelor (Deadlocks) inerente metodei 'fork' in medii async\n    try:\n        mp.set_start_method('spawn')\n    except RuntimeError:\n        pass # Contextul a fost deja setat",
        "    try:\n        mp.set_start_method('spawn', force=True)\n    except RuntimeError:\n        pass"
    ),
    (
        "        for _ in range(5): # Sarcina artificiala pentru demonstratie",
        "        for _ in range(5): # simulam workload CPU intens"
    ),
    (
        "def algo_invert(chunk, params=None):\n    res = 255 - chunk\n    for _ in range(5): # Sarcina artificiala de testare a procesorului",
        "def algo_invert(chunk, params=None):\n    # inversam culorile + load artificial CPU\n    res = 255 - chunk\n    for _ in range(5):"
    ),
    (
        "def algo_gaussian_blur(chunk, params=None):\n    iterations = params.get(\"iterations\", 10)\n    kernel = np.array([",
        "def algo_gaussian_blur(chunk, params=None):\n    if params is None:\n        params = {}\n    iterations = params.get(\"iterations\", 10)\n    \n    # gaussian Blur 3x3 kernel\n    kernel = np.array(["
    ),
    (
        "    res = chunk.copy()\n    for _ in range(iterations):\n        res = apply_kernel_3x3(res, kernel)",
        "    # aplicam de \"iterations\" ori ca sa ingreunam CPU-ul\n    res = chunk.copy()\n    for _ in range(iterations):\n        res = apply_kernel_3x3(res, kernel)"
    ),
    (
        "def algo_sobel_edge(chunk, params=None):\n    # Convertim la grayscale mai intai",
        "def algo_sobel_edge(chunk, params=None):\n    # scoatem culorile pt edge detection"
    ),
    (
        "    for _ in range(3): # Incarcare repetata a procesorului\n        gx = apply_kernel_3x3(gray_3d, kernel_x)",
        "    # repetam de 3 ori ca sa facem benchmark calumea\n    for _ in range(3):\n        gx = apply_kernel_3x3(gray_3d, kernel_x)"
    ),
    (
        "    res = chunk.copy().astype(np.float32)\n    for _ in range(10): # Iterare progresiva pentru workload",
        "    # adaugam in chunk-uri mici pentru a simula timpul de procesare\n    res = chunk.copy().astype(np.float32)\n    for _ in range(10): # dummy loop pentru a consuma cpu"
    ),
    (
        "def process_parallel_with_pool(pool, image_array, algo_name, params=None, num_processes=4):\n    height = image_array.shape[0]",
        "def process_parallel_with_pool(pool, image_array, algo_name, params=None, num_processes=4):\n    # calculam de mana cate randuri are fiecare chunk\n    height = image_array.shape[0]"
    ),
    (
        "def process_image_task(self, file_path: str, operations: list, mode: str):\n    img = Image.open(file_path).convert('RGB')\n    img_array = np.array(img)\n    # Rularea liniara a filtrelor pe blocul de memorie ...",
        "def process_image_task(self, file_path: str, operations: list, mode: str):\n    # functia de task Celery pt procesare imagini\n    # primim lista de operatii de la frontend\n    img = Image.open(file_path).convert('RGB')\n    img_array = np.array(img)"
    )
]

for old, new in replacements:
    if old in text:
        text = text.replace(old, new)
        print(f"Replaced: {old[:30]}...")
    else:
        print(f"NOT FOUND: {old[:30]}...")

with open('documentatie/Documentatie_latex/teza.tex', 'w') as f:
    f.write(text)

