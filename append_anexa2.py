with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    teza = f.read()

anexa2_latex = """
\\cleardoublepage
\\chapter*{Anexa 2. Interfața Grafică și Fluxul de Utilizare}
\\addcontentsline{toc}{chapter}{Anexa 2. Interfața Grafică și Fluxul de Utilizare}
\\markboth{Anexa 2}{Anexa 2}

Această anexă ilustrează vizual componentele principale ale interfeței cu utilizatorul (frontend-ul web) și modul în care acestea reacționează în mod asincron pe parcursul etapelor de selecție, așteptare (prin tehnica de \\textit{polling}) și procesare finală a datelor. Adițional, este prezentat și panoul de monitorizare \\textit{Flower}, care validează execuția sarcinilor distribuite la nivelul arhitecturii interne (backend).

\\vspace{1cm}

\\begin{figure}[htbp]
    \\centering
    \\includegraphics[width=0.9\\textwidth]{imagini/ss_ui_init.png}
    \\caption{Starea inițială a aplicației web, prezentând meniul de configurare a filtrelor și zona de încărcare a fișierelor.}
    \\label{fig:anexa_ui_init}
\\end{figure}

\\begin{figure}[htbp]
    \\centering
    \\includegraphics[width=0.9\\textwidth]{imagini/ss_ui_upload.png}
    \\caption{Interfața în faza de așteptare. Fiecărei imagini îi este atribuită starea PENDING pe durata prelucrării distribuite.}
    \\label{fig:anexa_ui_upload}
\\end{figure}

\\begin{figure}[htbp]
    \\centering
    \\includegraphics[width=0.9\\textwidth]{imagini/ss_ui_results.png}
    \\caption{Sistemul finalizând execuția (starea SUCCESS). Se raportează accelerarea globală obținută și se prezintă comparația vizuală.}
    \\label{fig:anexa_ui_results}
\\end{figure}

\\begin{figure}[htbp]
    \\centering
    \\includegraphics[width=0.95\\textwidth]{imagini/ss_flower_tasks.png}
    \\caption{Tabloul de bord Flower monitorizând în timp real sarcinile delegate către nodurile \textit{Celery}. Se observă statusul operațiunilor și duratele de execuție.}
    \\label{fig:anexa_flower}
\\end{figure}

"""

if "\\chapter*{Anexa 2" not in teza:
    teza = teza.replace("\\end{document}", anexa2_latex + "\\end{document}")
    with open('documentatie/Documentatie_latex/teza.tex', 'w') as f:
        f.write(teza)
    print("Anexa 2 adaugata cu succes.")
else:
    print("Anexa 2 deja exista!")

