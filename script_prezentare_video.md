# Script pentru Demonstrația Practică (Video / Live)
**Timp Total Estimat:** ~4.5 - 5 minute
**Ton:** Natural, propriu ție (conversational, dar profesionist)

---

### [PAUZĂ] (La secunda 00:00, video-ul stă pe loc) – ~40 secunde
**Tu:** "Vă prezint demonstrația practică a arhitecturii distribuite pe care am dezvoltat-o. Pentru a evidenția clar limitările și avantajele sistemului, am pregătit două scenarii de testare distincte. 

Primul scenariu este un test de stres negativ. Vom încărca un lot de 6 imagini de rezoluții diferite – una 4K, una 1080p și patru sub 1080p – și vom aplica niște filtre matematice foarte ușoare. Scopul aici este să demonstrăm momentul în care paralelizarea devine ineficientă din cauza costurilor de rețea. 

Al doilea scenariu va fi testul de putere brută, unde vom forța sistemul pe o singură imagine 4K cu cele mai grele filtre matematice. Dau play."

---

### [PLAY VIDEO] (00:00 - 00:30) – Vorbești fluent peste video
**Tu:** "În interfața dezvoltată în React, încarc acum lotul de 6 imagini de rezoluții mixte. 
Voi selecta filtrele Grayscale, Inversie de Culoare și o ajustare de Luminozitate la +85. Selectez modul 'Compară Performanța' pentru a rula acest lot, în fundal, atât pe un singur nucleu cât și distribuit pe toți cei 4 lucrători."

---

### [PLAY VIDEO] (00:31 - 01:21) – Așteptarea & Rezultatele primei runde
*(Video-ul rulează bara de încărcare)*
**Tu:** "Deși lucrătorii Celery rulează în fundal, interfața web rămâne responsivă prin acele notificări live de 'pending'."

*(Apar rezultatele. Pune pauză sau vorbește în timp ce dai scroll).*
**Tu (la metricele globale):** 
"Se poate observa că accelerarea globală a celor 6 imagini procesate este subunitară."

**Tu (în timp ce dai scroll pe prima poză - 4K):** 
"Aici la imaginea 4K, accelerarea este supraunitară datorită cantităților mari de date folosite în algoritmi."

**Tu (în timp ce dai scroll pe imaginile de 1080p și <1080p):** 
"La imaginea de fix 1080p, performanța este aproape egală, iar la celelalte de sub 1080p este mult mai eficientă metoda secvențială, deoarece timpul consumat de sistemul de operare pentru a face paralelizarea depășește timpul efectiv de aplicare a filtrelor."

---

### [PLAY VIDEO] (01:22 - 01:46) – Scenariul 2
**Tu:** "Acum trecem la scenariul ideal pentru acest sistem. Voi încărca doar imaginea 4K și îi voi aplica cele mai costisitoare filtre din proiect: blurul gaussian și detectarea de margini. Lansăm din nou comparația."

---

### [PLAY VIDEO] (01:47 - 02:07) – Trecerea pe Flower
*(Video-ul se mută pe panoul Flower)*
**Tu:** "În timp ce sistemul procesează, am deschis panoul de monitorizare Flower. Aici se vede clar activitatea din broker-ul Redis. Task-urile noastre trec în timp real din starea de `RECEIVED` în starea de `SUCCESS`, fiind preluate pe rând de lucrătorii noștri din fundal."

---

### [PLAY VIDEO] (02:08 - 02:25) – Rezultatul Final Scenariul 2
*(Video-ul se întoarce în aplicație și se afișează rezultatul)*
**Tu:** "După ce ne întoarcem pe aplicație, putem observa imaginea căreia i-a luat considerabil de mult timp să se proceseze. În acest caz este foarte clar cât de eficientă este paralelizarea deoarece, pe lângă faptul că avem un factor de accelerare mare (1.70x), acesta se și scalează mai bine cu cât crește timpul la procesarea secvențială. 

Vă mulțumesc!"
*(Sfârșit demonstrație)*
