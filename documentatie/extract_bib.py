import re

with open('/home/claudiu/Licenta/documentatie/cercetare_biblio.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Remove Zero-width spaces
content = content.replace('\u200b', '').replace('\x0c', '')

# Find all bibtex entries
# They start with @ and end with }
# We can find the start by finding "Fragment de cod" or just find the first @
start_idx = content.find('@book{gonzalez2018digital')
if start_idx == -1:
    start_idx = content.find('@')

bibtex_content = content[start_idx:]

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'a', encoding='utf-8') as f:
    f.write('\n\n% --- ADAUGATE DIN DEEP RESEARCH ---\n\n')
    f.write(bibtex_content)
    f.write('\n')

print("Success")
