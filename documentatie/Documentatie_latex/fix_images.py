import re

with open('teza.tex', 'r') as f:
    content = f.read()

# Make the annex images large again
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ss_ui_init.png}',
    r'\includegraphics[width=0.9\textwidth]{imagini/ss_ui_init.png}'
)
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ss_ui_upload.png}',
    r'\includegraphics[width=0.9\textwidth]{imagini/ss_ui_upload.png}'
)
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ss_ui_results.png}',
    r'\includegraphics[width=0.9\textwidth]{imagini/ss_ui_results.png}'
)
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ss_flower_tasks.png}',
    r'\includegraphics[width=0.95\textwidth]{imagini/ss_flower_tasks.png}'
)

# Make ui_dash_top and ui_dash_results smaller in content
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ui_dash_top.png}',
    r'\includegraphics[width=0.45\textwidth]{imagini/ui_dash_top.png}'
)
content = content.replace(
    r'\includegraphics[width=0.65\textwidth]{imagini/ui_dash_results.png}',
    r'\includegraphics[width=0.45\textwidth]{imagini/ui_dash_results.png}'
)

with open('teza.tex', 'w') as f:
    f.write(content)

print("Images adjusted.")
