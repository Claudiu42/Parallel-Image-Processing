with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    text = f.read()

replacements = [
    (
        "    # apelam C/C++ nativ din SciPy pt performanta",
        "    # utilizam implementarea nativa din scipy pentru eficienta"
    ),
    (
        "    try:\n        mp.set_start_method('spawn', force=True)\n    except RuntimeError:\n        pass",
        "    # fortam metoda spawn pentru a evita blocajele de memorie\n    try:\n        mp.set_start_method('spawn', force=True)\n    except RuntimeError:\n        pass # trecem mai departe daca a fost deja setata"
    ),
    (
        "        for _ in range(5): # simulam workload CPU intens",
        "        for _ in range(5): # introducem o sarcina repetitiva pentru a testa procesorul"
    ),
    (
        "def algo_invert(chunk, params=None):\n    # inversam culorile + load artificial CPU\n    res = 255 - chunk\n    for _ in range(5):",
        "def algo_invert(chunk, params=None):\n    # inversam culorile si solicitam procesorul suplimentar\n    res = 255 - chunk\n    for _ in range(5):"
    ),
    (
        "    # gaussian Blur 3x3 kernel\n    kernel = np.array([",
        "    # definim matricea de convolutie pentru netezire\n    kernel = np.array(["
    ),
    (
        "    # aplicam de \"iterations\" ori ca sa ingreunam CPU-ul\n    res = chunk.copy()\n    for _ in range(iterations):",
        "    # aplicam filtrul succesiv pentru a creste efortul de calcul\n    res = chunk.copy()\n    for _ in range(iterations):"
    ),
    (
        "def algo_sobel_edge(chunk, params=None):\n    # scoatem culorile pt edge detection",
        "def algo_sobel_edge(chunk, params=None):\n    # eliminam culorile pentru a extrage corect contururile"
    ),
    (
        "    # repetam de 3 ori ca sa facem benchmark calumea\n    for _ in range(3):",
        "    # repetam operatiunile pentru a permite masurarea timpilor\n    for _ in range(3):"
    ),
    (
        "    # adaugam in chunk-uri mici pentru a simula timpul de procesare\n    res = chunk.copy().astype(np.float32)\n    for _ in range(10): # dummy loop pentru a consuma cpu",
        "    # adaugam in chunk-uri mici pentru a simula timpul de procesare\n    res = chunk.copy().astype(np.float32)\n    for _ in range(10): # repetam adunarea pentru a simula un algoritm complex"
    ),
    (
        "def process_parallel_with_pool(pool, image_array, algo_name, params=None, num_processes=4):\n    # calculam de mana cate randuri are fiecare chunk",
        "def process_parallel_with_pool(pool, image_array, algo_name, params=None, num_processes=4):\n    # determinam numarul de randuri alocat fiecarui procesor"
    ),
    (
        "def process_image_task(self, file_path: str, operations: list, mode: str):\n    # functia de task Celery pt procesare imagini\n    # primim lista de operatii de la frontend",
        "def process_image_task(self, file_path: str, operations: list, mode: str):\n    # definim functia asincrona rulata in fundal\n    # procesam lista de filtre ceruta de utilizator"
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
