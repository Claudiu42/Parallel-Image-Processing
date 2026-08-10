# Notițe Interviu Master BIOSINF

**Răspuns la întrebarea posibilă: „Ce legătură au imaginile cu semnalele?”**
> „O imagine este un semnal digital 2D (o matrice de valori/intensități). Prelucrarea imaginilor este o ramură a prelucrării semnalelor (DSP). Filtrele pe care le-am aplicat sunt filtre digitale (trece-jos/trece-sus) aplicate pe 2 dimensiuni.”

---

### 1. Despre ce e licența (Scurt și la obiect)
* Am făcut o **aplicație cloud** unde userii încarcă imagini și le aplică diverse filtre.
* Ideea a fost să iau **algoritmi de prelucrare de imagini** (care consumă destul de mult) și să îi rulez eficient într-o arhitectură de **microservicii**.
* Am vrut să văd cum pot scala procesarea folosind **paralelizarea în cloud**.

### 2. Algoritmii folosiți (Partea de „Semnale / Imagini”)
*Din perspectiva procesării, am implementat algoritmi de manipulare a imaginilor (operații pe semnale 2D):*

* **Filtre spațiale (aplicate prin Convoluție 2D):**
  * **Gaussian Blur --> FILTRU TRECE-JOS (Low-Pass Filter)**
    * *Ce face:* Elimină  yh frecvențele înalte (zgomotul, detaliile fine).
    * *Efect:* Netezește (blurează) imaginea. E vital ca pas de „curățare” înainte de orice altă procesare.
  * **Sobel Edge Detection --> FILTRU TRECE-SUS (High-Pass Filter)**
    * *Ce face:* Lasă să treacă doar frecvențele înalte (schimbările bruște de contrast/culoare).
    * *Efect:* Calculează derivata matematică pe axele X și Y pentru a desena contururile obiectelor.

* **Modificări pe pixel (Operații punctuale, NU sunt filtre spațiale):**
  * **Grayscale:** Conversie din RGB (3D) în luminanță (1D). (Reducere dimensionalitate)
  * **Brightness & Invert:** Operații liniare pe valoarea pixelilor. (Fără convoluție)

### 3. Cum le-am făcut să meargă rapid (Cloud / Arhitectură)
* Arhitectura e formată din **React** *(interfața web)*, **FastAPI** *(serverul backend)*, **Redis** *(bază de date ultra-rapidă)* și **Celery** *(muncitorul din fundal)*.
* În loc să blochez aplicația procesând poze mari secvențial, **Celery** și **Redis** preiau sarcinile și aplică filtrele **în paralel**.
* Am făcut și teste de performanță: am calculat **timpul de execuție, speedup-ul și eficiența** ca să demonstrez concret că arhitectura distribuită face treaba mult mai rapidă.

### 4. Concluzie (Motivația pentru Masterul BIOSINF)
* Licența mi-a pus la punct partea de infrastructură de cloud și algoritmii de bază pe imagini statice. Însă, vreau ca la acest master să **duc treaba la nivelul următor**.
* Îmi doresc să fac tranziția către un domeniu cu aplicabilitate directă în securitate: **Biometria** (cum ar fi recunoașterea facială sau analiza trăsăturilor).
* Practic, scopul meu e să folosesc arhitectura scalabilă pe care o stăpânesc deja și să o extind cu cunoștințele de aici, profitând exact de materii precum **„Analiza și prelucrarea digitală a semnalelor video”** și **„Tehnologii biometrice”**.

---

### 🚨 CHEAT SHEET: Dacă te întreabă de Convoluție / Filtre

**1. Ce este aia „Convoluție 2D”? Cum îi explici:**
> „Imaginați-vă imaginea ca pe o tablă uriașă de șah (o matrice de pixeli). Convoluția înseamnă să iau o matrice mult mai mică, de exemplu 3x3 (care se numește **Kernel** sau **Mască**), și să o plimb pas cu pas peste toată imaginea. La fiecare pas, înmulțesc valorile din kernel cu pixelii de dedesubt și fac suma. Rezultatul e noul pixel din imaginea procesată.”

**2. Care e faza cu „Frecvența” într-o imagine?**
* **Frecvență Înaltă:** Locurile unde culoarea se schimbă foarte brusc (ex: conturul unei fețe, o margine neagră pe fundal alb, sau zgomotul/puriceii).
* **Frecvență Joasă:** Zonele unde culoarea e uniformă (ex: un cer albastru sau un perete).

**3. De ce Gaussian e „Trece-Jos” (Low-Pass)?**
> „Kernel-ul (matricea) de la Gaussian face practic o medie ponderată a pixelilor vecini. Făcând media, diferențele bruște dispar --> frecvențele înalte (zgomotul) sunt tăiate, și **trec doar frecvențele joase** (trece-jos). Imaginea devine blurată/fină.”

**4. De ce Sobel e „Trece-Sus” (High-Pass)?**
> „Kernel-ul de la Sobel are valori negative pe o parte și pozitive pe cealaltă (ex: -1, 0, 1). Când face înmulțirea, el efectiv **scade** pixelii din stânga din pixelii din dreapta (face derivata). Dacă zona e uniformă (frecvență joasă), rezultatul e 0 (negru). Dacă există o margine bruscă (frecvență înaltă), rezultatul e mare --> marginea devine albă. Deci **trec doar frecvențele înalte** (trece-sus).”

---

### 🚨 CHEAT SHEET 2: Dacă te întreabă de Arhitectură / Cloud

**1. Ce înseamnă „Microservicii”?**
> „În mod clasic, o aplicație e *monolitică* (tot codul e la un loc, o singură aplicație masivă). Eu am folosit **microservicii**, adică am spart aplicația în bucăți mici și independente: Frontend-ul (React) e separat, Backend-ul (FastAPI) e separat, baza de date e separată, iar Worker-ul care face munca grea (Celery) e separat. Avantajul? Dacă trebuie să procesez milioane de imagini, pot să pornesc încă 10 workeri (să scalez), fără să fiu nevoit să copiez toată baza de date sau frontend-ul.”

**2. Cum funcționează „Paralelizarea în Cloud” la tine? (Celery + Redis)**
> „Când un user încarcă 100 de imagini, dacă le-aș procesa **secvențial** (una după alta), ar dura enorm. Așa că le procesez **în paralel** (simultan). Backend-ul meu nu procesează imaginile, ci pune 100 de "bilețele de comandă" (task-uri) într-o bază de date rapidă, numită **Redis** (Message Broker). Eu am mai mulți workeri **Celery** care rulează în același timp. Fiecare se uită în Redis, ia câte un bilețel și procesează poza. Astfel, trag toți în același timp și fac treaba mult mai rapid.”
