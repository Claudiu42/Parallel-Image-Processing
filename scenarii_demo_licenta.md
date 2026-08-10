# Scenarii pentru Demonstrația Practică (Demo)

Acest document conține planul de acțiune pentru demonstrația practică (Live sau Inregistrată) a aplicației tale, creat special pe baza cerințelor profesorilor din ETTI/UPB și a regulamentului oficial (`qa_prez_diploma.pdf`).

> [!IMPORTANT]
> **De ce îți trebuie un Video de Backup?**
> Profesorii menționează: *"Mai des decît credeți: demonstrații eșuate!"* și cer obligatoriu *"o filmare cu sistemul funcționând în condiții optime"*. Deși aplicația ta nu depinde de lumina din sală (cum e la hardware), ea depinde de Docker, memorie RAM, și conexiune. Dacă laptopul tău se blochează la prezentare, pui video-ul și ai salvat nota.

---

## 🎯 Reguli de Aur (din mail-ul profesorului)
1. **Fii concis (Max 5 minute de demo)**: Profesorii se plictisesc repede. Treci direct la subiect.
2. **Fără detalii inutile**: NU arăta cum pornești Docker-ul din terminal sau cum se face un build. Aplicația trebuie să fie deja pornită când comisia se uită la tine.
3. **Fără erori**: Arată doar "Happy Flow"-ul (cazul în care totul merge perfect).

---

## 🎬 Scenariul Principal (Pentru Video-ul de Backup / Prezentare)
*Acesta este scenariul perfect, pas cu pas, pe care trebuie să îl înregistrezi folosind un program de Screen Recording (ex: OBS Studio, Windows Game Bar) pentru a avea un backup.*

### Pasul 1: Prezentarea Interfeței (0:00 - 0:30)
- **Acțiune:** Deschide browserul pe `http://localhost:3000`.
- **Ce spui:** *"Aceasta este interfața web dezvoltată în React. Este concepută să fie curată și intuitivă, permițând utilizatorului să aplice filtre complexe pe imagini."*

### Pasul 2: Lansarea unei procesări "Grele" (0:30 - 1:30)
- **Acțiune:** Încarcă o imagine foarte mare (ex: o poză 4K sau `Tree_of_Dreams.webp` dacă e mare). Selectează un filtru care consumă resurse masive (ex: **Gaussian Blur** sau **Sobel Edge Detection**).
- **Acțiune:** Apasă butonul de procesare.
- **Ce spui:** *"Am ales să aplicăm un filtru Gaussian pe o imagine 4K. În mod normal, pe o arhitectură monolitică, asta ar bloca complet serverul. Însă, pentru că am decuplat procesarea în microservicii, interfața frontend rămâne 100% responsivă, iar progresul este transmis în timp real prin WebSockets."*

### Pasul 3: „Privirea sub capotă” - Arhitectura (1:30 - 2:30)
- **Acțiune:** Până se procesează imaginea, dă click pe un alt tab din browser unde ai deja deschis **Panoul Celery Flower** (`http://localhost:5555`).
- **Ce spui:** *"În fundal, API-ul din FastAPI a pasat imaginea prin Redis către sistemul distribuit Celery. Aici, în panoul de monitorizare Flower, puteți vedea instanțele de Worker cum preiau și procesează pachetele în paralel pe mai multe nuclee."* (Aici poți arăta cu mouse-ul spre numărul de task-uri active/procesate).

### Pasul 4: Rezultatul și Performanța (2:30 - 3:30)
- **Acțiune:** Întoarce-te pe tab-ul aplicației exact când rezultatul apare pe ecran.
- **Acțiune:** Joacă-te puțin cu slider-ul de „Before/After” ca să arăți rezultatul vizual.
- **Ce spui:** *"După cum vedeți, sistemul a asamblat rezultatul asincron. Datorită procesării paralele, timpul de execuție a scăzut semnificativ față de rularea secvențială, demonstrând un factor de accelerare (Speedup) solid, fix cum am fundamentat în lucrare."*

---

## 💡 Sfaturi pentru Înregistrare (Video-ul de Backup)
* Fă o înregistrare de ecran (*Screen Record*) clară, la rezoluție 1080p, pe tot ecranul.
* Nu trebuie să înregistrezi cu vocea ta neapărat (deși ajută). Dacă o faci fără voce, vei vorbi tu live în sală în timp ce video-ul curge pe fundal. Asta e tactica preferată de mulți profesori, pentru că elimină emoțiile de genul "sper să nu crape aplicația".
* Pune video-ul pe stick-ul USB într-un folder separat `Demo_Video.mp4`.

## 🛠 Sfaturi pentru Demo-ul Live (Dacă decizi să îl faci)
* Rulează `docker-compose up` cu mult înainte să intri la prezentare.
* Fă un test de upload exact înainte să te strige comisia.
* Ține tab-ul de *Flower* deschis dinainte, nu scrie tu `localhost:5555` în fața lor.
* Alege poze care știi SIGUR că se procesează în maxim 10-20 de secunde. Nimeni nu vrea să se uite la un ecran de încărcare timp de 2 minute. Dacă imaginea durează mult, pune un video!
