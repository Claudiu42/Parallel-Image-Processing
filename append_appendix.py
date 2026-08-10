import re

# 1. Read algorithms.py
with open('backend/algorithms.py', 'r') as f:
    algos_code = f.read()

# 2. Read tasks.py
with open('backend/tasks.py', 'r') as f:
    tasks_code = f.read()

# 3. Read main.py and extract routes
with open('backend/main.py', 'r') as f:
    main_code = f.read()
main_routes = main_code[main_code.find('@app.post("/upload"'):]

# 4. Read App.jsx and extract logic
with open('frontend/src/App.jsx', 'r') as f:
    app_lines = f.readlines()

app_logic_lines = []
in_app = False
for line in app_lines:
    if "function App()" in line:
        in_app = True
    if in_app:
        app_logic_lines.append(line)
        if "const wallClockTime" in line:
            break

app_logic = "".join(app_logic_lines)

# Create LaTeX block
appendix_latex = f"""
\\cleardoublepage
\\chapter*{{Anexa 1. Codul Sursă al Aplicației}}
\\addcontentsline{{toc}}{{chapter}}{{Anexa 1. Codul Sursă al Aplicației}}
\\markboth{{Anexa 1}}{{Anexa 1}}

Această anexă prezintă secțiunile esențiale de cod sursă dezvoltate pentru implementarea lucrării. Au fost excluse fișierele de configurare standard, definițiile șabloanelor de design web (HTML/CSS) și importurile implicite ale framework-urilor pentru a evidenția exclusiv contribuția algoritmică și arhitecturală (matematica procesării și logica stărilor asincrone).

\\vspace{{0.5cm}}
\\textbf{{1. Algoritmii Matematici (backend/algorithms.py)}}

Acest modul conține logica pură de procesare a blocurilor de pixeli (chunk-uri).
\\begin{{lstlisting}}[language=Python]
{algos_code}
\\end{{lstlisting}}

\\cleardoublepage
\\textbf{{2. Gestiunea Asincronă a Memoriei (backend/tasks.py)}}

Aici sunt definiți workerii Celery care preiau algoritmii și îi execută pe procese separate.
\\begin{{lstlisting}}[language=Python]
{tasks_code}
\\end{{lstlisting}}

\\cleardoublepage
\\textbf{{3. API Gateway (backend/main.py)}}

Acestea sunt rutele centrale FastAPI (extrase din fișierul principal, omițând configurările de securitate CORS și inițializarea serverului).
\\begin{{lstlisting}}[language=Python]
# extragem doar functiile efective de upload si status din aplicatie
{main_routes}
\\end{{lstlisting}}

\\cleardoublepage
\\textbf{{4. Logica React pentru Sincronizare (frontend/src/App.jsx)}}

Am extras strict stările `useState` și metoda de Polling (`useEffect`) care menține legătura asincronă cu serverul, ignorând partea de vizual / randare UI (HTML).
\\begin{{lstlisting}}[language=JavaScript]
// extras doar logica de comunicare si stocare a starii in react
{app_logic}
\\end{{lstlisting}}

\\end{{document}}
"""

with open('documentatie/Documentatie_latex/teza.tex', 'a') as f:
    f.write(appendix_latex)

