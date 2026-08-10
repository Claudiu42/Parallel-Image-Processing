import re

# 1. Read original referinte.bib (it only has the first 45 entries now because I truncated it)
with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'r', encoding='utf-8') as f:
    orig_bib = f.read()

# 2. Read cercetare_biblio.txt
with open('/home/claudiu/Licenta/documentatie/cercetare_biblio.txt', 'r', encoding='utf-8') as f:
    content = f.read()

content = content.replace('\u200b', '').replace('\x0c', '')

start_idx = content.find('@book{gonzalez2018digital')
end_idx = content.find('Lucrări citate')
if end_idx == -1:
    end_idx = len(content)

bibtex_content = content[start_idx:end_idx]

# 3. Remove duplicates from bibtex_content
bibtex_content = re.sub(r'@article\{polesel2000image.*?\n\}\n?', '', bibtex_content, flags=re.DOTALL)
bibtex_content = re.sub(r'@inproceedings\{tomasi1998bilateral.*?\n\}\n?', '', bibtex_content, flags=re.DOTALL)
bibtex_content = re.sub(r'@article\{gustafson1988reevaluating.*?\n\}\n?', '', bibtex_content, flags=re.DOTALL)

# 4. Add missing rfc9113
missing_rfc = """
@misc{rfc9113,
  title={{HTTP/2}},
  author={Thomson, M. and Nottingham, M.},
  howpublished={RFC 9113},
  publisher={RFC Editor},
  year={2022},
  month={June},
  url={https://www.rfc-editor.org/info/rfc9113}
}
"""

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'w', encoding='utf-8') as f:
    f.write(orig_bib)
    f.write('\n\n% --- ADAUGATE DIN DEEP RESEARCH ---\n\n')
    f.write(bibtex_content)
    f.write(missing_rfc)
    f.write('\n')

print("Fixed!")
