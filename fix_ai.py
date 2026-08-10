import re

with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    text = f.read()

replacements = {
    "În era digitală contemporană, volumul de date vizuale generate și stocate la nivel global a atins proporții fără precedent.": 
    "În prezent, volumul de date vizuale generate și stocate la nivel global a atins proporții imense.",

    "Mai mult, în aplicațiile web moderne, o rutină de procesare secvențială greoaie blochează adesea bucla principală de evenimente":
    "De asemenea, în aplicațiile web moderne, o rutină de procesare secvențială greoaie blochează adesea bucla principală de evenimente",

    "Odată cu încetinirea Legii lui Moore și atingerea limitelor fizice privind frecvența maximă a unui singur nucleu de procesor, industria software a fost forțată să își schimbe abordarea":
    "Din cauza limitărilor fizice privind frecvența maximă a unui singur nucleu de procesor, industria software a fost forțată să își schimbe abordarea",

    "Mai mult, lucrarea își propune să expună și să rezolve probleme subtile de inginerie a sistemelor de operare":
    "Adițional, lucrarea își propune să expună și să rezolve probleme de inginerie a sistemelor de operare",

    "constituie nucleul practic al lucrării.":
    "constituie partea aplicativă a lucrării.",

    "Odată cu exponențierea volumului de date vizuale generate în aplicațiile moderne, procesarea secvențială a devenit insuficientă":
    "Din cauza creșterii volumului de date vizuale generate în aplicațiile moderne, procesarea secvențială a devenit insuficientă",

    "Mai mult, pe un hardware cu memorie finită":
    "De asemenea, pe un hardware cu memorie finită",

    "Mai mult, legea teoretică trebuie actualizată":
    "În practică, legea teoretică trebuie actualizată",

    "Mai mult, când concurența web (\\textit{High-Load}) expune platforma":
    "Totuși, când concurența web (\\textit{High-Load}) expune platforma",

    "Mai mult, \\texttt{NumPy} transferă greutatea":
    "Adițional, \\texttt{NumPy} transferă greutatea",
    
    "Mai mult, decodificarea și normalizarea imaginilor":
    "De asemenea, decodificarea și normalizarea imaginilor",

    "în favoarea unor sisteme robuste":
    "în favoarea unor sisteme stabile",

    "În concluzie, scalabilitatea ideală":
    "Așadar, scalabilitatea ideală",

    "asigură o robustețe ridicată la defecțiuni":
    "asigură o stabilitate ridicată la defecțiuni",

    "trecere --- de la simpla implementare":
    "trecere de la simpla implementare",

    "Mai mult, experimentele tehnice derulate":
    "Totodată, experimentele tehnice derulate",

    "În concluzie, arhitectura propusă servește nu doar ca o simplă aplicație web de filtrare, ci ca o structură robustă și scalabilă, aptă de a susține integrarea algoritmilor complecși":
    "Pentru a sintetiza, arhitectura propusă servește ca o structură stabilă și scalabilă, capabilă să susțină integrarea algoritmilor complecși"
}

for old, new in replacements.items():
    if old in text:
        text = text.replace(old, new)
        print(f"Replaced: {old[:30]}...")
    else:
        print(f"NOT FOUND: {old[:30]}...")

with open('documentatie/Documentatie_latex/teza.tex', 'w') as f:
    f.write(text)
