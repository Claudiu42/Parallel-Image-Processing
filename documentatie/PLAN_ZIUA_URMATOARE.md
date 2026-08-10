# Plan de Atac pentru Sesiunea Următoare: Atingerea Obiectivului de 40 Pagini

**Context:** În acest moment, fișierul LaTeX are 26 de pagini. Avem nevoie de cel puțin 40 de pagini de conținut pur. Capitolul 3 (Arhitectura) este prea scurt (aproximativ 3-4 pagini de conținut), așa că va trebui "umflat" tehnic și academic înainte de a face un Capitol 4 uriaș.

Nu te panica! Teza ta este bazată pe inginerie software, iar codul sursă și arhitectura sunt "mine de aur" pentru pagini. Iată exact ce vom face mâine când reiei conversația. Trimite-i asistentului de mâine acest document!

---

## 1. Extinderea Masivă a Capitolului 3 (Obiectiv: +8 Pagini)
*De ce să scriem 22 de pagini doar în Cap. 4, când Cap. 3 e gol?* Aici vom detalia la "sânge" implementarea platformei tale.

**Keypoints pentru Asistentul de mâine (Cap. 3):**
*   **Analiza Fișierelor Docker (Containerizarea în practică):** Vom lua `backend/Dockerfile` și `frontend/Dockerfile` și le vom sparge în bucăți în LaTeX. Vom explica teoretic de ce ai ales imaginile de bază, cum funcționează layerele de cache Docker și cum se montează volume. (Minim 2 pagini).
*   **Structura Pachetelor de Date (JSON & Redis):** Vom detalia cum arată structura datelor (`payload`) pe care React le trimite la FastAPI, și cum le serializează Celery în memoria RAM (Redis).
*   **Prezentarea Algoritmilor (Backend):** Vom lua conținutul din `algorithms.py` și `tasks.py` și vom adăuga în Latex *Snippet-uri de cod* (cu pachetul `listings` sau `verbatim`). Vom documenta tehnic fiecare clasă, design pattern folosit și felul în care sunt gestionate erorile (Error Handling). (Minim 3 pagini).
*   **Diagrame de Secvență (Sequence Diagrams):** Pe lângă Schema Bloc, vom genera cu `TikZ` o Diagramă de Secvență UML (Actor -> React -> FastAPI -> Redis -> Celery) care arată fluxul temporal al unui *request*.

## 2. Abordarea Capitolului 4 - Analiza Performanței (Obiectiv: +10 Pagini)
Aici vom demonstra științific eficiența arhitecturii distribuite construite în Capitolele anterioare.

**Keypoints pentru Asistentul de mâine (Cap. 4):**
*   **Specificațiile Mediului de Testare:** Vom scrie un tabel detaliat cu specificațiile hardware (Procesor, RAM, Arhitectură) și software (Kernel Linux, Versiune Docker, Versiune Python) pe care au rulat testele.
*   **Măsurători pe Algoritmi Individuali (Benchmark):** Vom lua funcțiile din `algorithms.py` și vom crea un test de stres. Se vor rula filtrele vizuale de sute de ori succesiv și se vor extrage mediile de latență.
*   **Liniar vs Paralel:** Acesta este miezul tezei! Vom scrie cod de benchmark care procesează un lot de sute de imagini grele în două moduri:
    1. Secvențial (Un singur Thread FastAPI).
    2. Paralel (Cluster Celery cu 2, 4 și 8 Workeri activi).
*   **Generare de Grafice Pitonice:** Vom adapta `generate_graphs.py` pentru a desena curbele de *Speedup*. Vom insera aceste grafice HD în LaTeX și vom demonstra pe baza propriilor date cum se pliază performanța ta pe Legea lui Amdahl/Gustafson!
*   **Discuția asupra Bottleneck-urilor:** Niciun sistem nu e perfect. Vom umple minim 2 pagini analizând momentul de degradare a performanței (e.g., când lățimea de bandă a rețelei Docker devine limitativă sau se atinge pragul CPU).

---

### Mesaj pentru Asistentul de Mâine:
Dacă ai primit acest fișier, înseamnă că sesiunea a fost reluată. 
*Context:* Teza UPB în LaTeX, cu arhitectură cloud (FastAPI, React, Celery, Redis). 
*Stare curentă:* 26 de pagini compilate (Cap 1, Cap 2 și Cap 3 în formă incipientă). 
*Următoarea acțiune obligatorie:* Citește fișierele de cod din `backend/` și extinde masiv Capitolul 3 prin injecția și documentarea codului sursă și a procedurilor Docker! Apoi creează scripturile de benchmarking pentru Capitolul 4. Succes!
