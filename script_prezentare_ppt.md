# Script Prezentare PowerPoint (8-10 minute)
**Regula de aur:** Nu citi de pe foaie. Folosește acest script ca să înțelegi *cum* să legi ideile între ele pe limbajul tău. Când ești la proiector, uită-te la comisie și arată spre ecran.

---

### Slide 1: Titlu (0:00 - 0:30)
„Bună ziua! Mă numesc Claudiu Chiru, iar astăzi vă voi prezenta lucrarea mea de licență intitulată *Aplicație Cloud pentru Procesarea Paralelă a Imaginilor*, realizată sub îndrumarea domnului Șef de lucrări George Valentin Stoica și a doamnei Șef de lucrări Elena Cristina Stoica.”

### Slide 2: Cuprins (0:30 - 0:45)
„Pentru a vă oferi o imagine de ansamblu, prezentarea este structurată astfel: prima dată vom discuta despre scopul și obiectivele aplicației, apoi vă voi arăta arhitectura și modul de implementare a paralelizării, iar la final ne vom concentra pe analiza de performanță, provocările întâmpinate și un scurt demo video.”

### Slide 3: Scopul Proiectului (0:30 - 1:00)
„Ideea acestui proiect a plecat de la o problemă: în ziua de azi, imaginile au rezoluții din ce în ce mai mari, iar dacă vrem să le aplicăm filtre complexe, abordarea clasică – adică procesarea secvențială – nu mai face față și ajunge să blocheze aplicația. 
Prin urmare, scopul meu a fost să asamblez o arhitectură de microservicii capabilă să depășească limitările fizice ale unui singur calculator, pentru a demonstra și analiza practic eficiența paralelizării calculelor matematice în Cloud.”

### Slide 4: Obiectivele Lucrării (1:00 - 1:30)
„Pentru a realiza acest lucru, am avut patru mari obiective:
1. Să construiesc o arhitectură asincronă, bazată pe microservicii.
2. Să implementez de la zero filtre de imagine folosind strict operații pe matrice, care sunt mult mai rapide.
3. Să optimizez modul în care e folosită memoria RAM pentru a nu bloca sistemul.
4. Și, cel mai important, să demonstrez la final prin analize de performanță când este rentabilă această paralelizare și când nu.”

### Slide 5: Arhitectura Monolit vs Microservicii (1:30 - 2:30)
„Când construiești o aplicație tradițională (un monolit), toată munca grea pică pe același fir de execuție cu interfața grafică. Rezultatul? Când procesezi o poză, îngheață ecranul.
Eu am ales să sparg sistemul în microservicii. După cum vedeți pe schemă, am decuplat complet partea de interfață web de nodurile de procesare intensivă. Astfel, eu pot să scalez doar partea de workeri din fundal, în funcție de câtă putere de calcul am nevoie, fără să afectez experiența utilizatorului.”

### Slide 6: Pipeline-ul Arhitecturii (2:30 - 3:30)
„Aici se vede exact cum comunică aceste servicii între ele. 
Avem un frontend făcut în React care comunică printr-un API cu serverul de FastAPI. Acest server nu procesează direct imaginile, ci ia cererea și o aruncă într-o coadă gestionată de Redis. Mai departe, workerii din Celery preiau pe rând aceste sarcini și le execută. Pentru că am decuplat cererile în acest fel, utilizatorul nu primește erori de Timeout, chiar dacă poza durează 20 de secunde să se facă.”

### Slide 7: Algoritmi Implementați (3:30 - 4:15)
„Pentru partea de procesare efectivă, am implementat 5 algoritmi bazați pe operații cu matrice folosind NumPy. Este foarte important de menționat că nu m-am folosit de funcții gata făcute din biblioteci externe de tip "black-box". Toți algoritmii, inclusiv convoluțiile, sunt scriși matematic de la zero la nivel de cod.
Am ales filtre cu complexitate redusă, cum ar fi Inversia de culoare sau Grayscale-ul, care folosesc operații liniare simple, dar și filtre cu complexitate ridicată, cum ar fi Blur-ul Gaussian și operatorul Sobel pe care îl vedeți pe ecran, care detectează marginile folosind convoluții matematice custom pe matrice.”

### Slide 8: Partiționarea Datelor și Optimizări (4:15 - 5:15)
„Cum facem mai exact ca o imagine să se proceseze pe mai multe nuclee simultan? Luăm imaginea și o împărțim pe orizontală în blocuri egale de date. Aceste bucăți sunt trimise asincron către un grup de workeri. Aici am implementat o soluție inginerească foarte importantă pentru performanță: am folosit mecanismul *Zero-Copy*. Adică nu trimitem efectiv zeci de megabytes prin rețea, ci trimitem doar referința către memoria partajată. Fiecare procesor își face treaba pe bucățica lui de imagine, iar la final le lipim la loc.”

### Slide 9: Setul de Date și Metodologia (5:15 - 5:45)
„Pentru a demonstra concret performanța, am ales să folosesc o imagine sintetică 4K generată direct în memorie. Asta ne permite să testăm strict puterea de calcul a procesorului, izolând restul sistemului și neluând în calcul timpii inutili de citire a datelor de la periferice.”

### Slide 10: Rezultate - Timpul de Execuție (5:45 - 6:45)
„Pe acest prim grafic se poate vedea rezultatul esențial al cercetării mele. Când folosim 8 workeri în paralel, ce se întâmplă cu timpul de rulare?
La algoritmii complecși (Gaussian Blur și Sobel), timpul a scăzut masiv de la ~7-8 secunde la ~3-5 secunde. 
Însă priviți cu atenție la algoritmii ușori, cum e Inversia de culoare: timpul secvențial era 0.07 secunde, iar în paralel a crescut la 0.49 secunde! Adică sistemul paralelizat e mult mai lent. De ce? Pentru că timpul consumat de sistemul de operare pentru a trimite datele depășește efectiv timpul necesar să aplice filtrul în sine. E un exemplu clasic unde limitarea provine din transferul de date, nu din procesor.”

### Slide 11: Factorul de Accelerare (6:45 - 7:30)
„Graficul de Speedup ilustrează exact această dinamică pentru toți cei 5 algoritmi. Linia roșie delimitează granița accelerării. Pentru filtrele cu complexitate redusă care nu trec de linia de $1.0\times$, costurile de transfer anulează procesarea. Însă pe partea cealaltă, algoritmii cu complexitate ridicată obțin un *Speedup* de 1.7x – 1.8x, validând eficiența arhitecturii.”

### Slide 12: Scalabilitatea în funcție de Nuclee (7:30 - 8:00)
„Pentru a aprofunda această limită de scalabilitate, am izolat algoritmul Sobel și i-am plotat Factorul de Accelerare (Speedup) pe 1, 2, 4, 8 și 16 nuclee. Graficul ne arată foarte clar cum accelerarea urcă frumos până atinge un maxim de 1.89x la 8 nuclee, moment care reprezintă vârful optim de performanță. La 16 nuclee graficul scade înapoi la 1.72x. Acest fenomen apare deoarece timpul consumat de sistem pentru a comunica cu prea mulți workeri devine mai mare decât procesarea în sine, dictând o limită teoretică maximă pe care hardware-ul pur și simplu nu o poate depăși.”

### Slide 13: Sinteza Analizei de Performanță (8:00 - 8:30)
„Dacă tragem linia sub aceste grafice, observăm exact limitările sistemelor distribuite reale. 
Pentru sarcini cu complexitate redusă avem o penalizare mare de transfer, pentru că trimitem date prin rețea degeaba. Dar pentru sarcini cu complexitate ridicată care țin efectiv procesorul ocupat, arhitectura ne ajută să scădem timpii considerabil. Concluzia este clară: paralelizarea este eficientă pentru filtre complecse, însă trebuie să avem grijă la limita de scalabilitate – folosirea unui număr excesiv de workeri va crește timpul de execuție din cauza traficului prea mare de date.”

### Slide 14 și 15: Contribuții și Concluzii Finale (8:30 - 9:00)
„În concluzie, consider că proiectul și-a atins obiectivele. Am construit un sistem distribuit complet (Full-Stack), folosind instrumente cloud moderne, care poate să gestioneze cereri concurente de calcul, să le distribuie inteligent, rezolvând elegant capcanele de memorie și procesare.
Cea mai importantă lecție din tot benchmarking-ul pe care l-am făcut este că paralelizarea este incredibil de utilă și scalează foarte bine pe sarcini matematice grele, dar nu este o soluție magică universală: pentru filtre ușoare, costurile de rețea anulează complet beneficiul puterii de calcul.

Vă mulțumesc pentru atenție, și acum putem trece la demonstrația practică a aplicației (demo-ul).”
*(Aici pui videoclipul și începi discursul pentru demo pe care l-am făcut înainte).*
