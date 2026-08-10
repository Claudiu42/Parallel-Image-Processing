import re

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'r', encoding='utf-8') as f:
    content = f.read()

# We only care about the ones added from deep research
start_idx = content.find('% --- ADAUGATE DIN DEEP RESEARCH ---')
if start_idx != -1:
    content = content[start_idx:]

titles = re.findall(r'title\s*=\s*[\{"](.*?)[\\}"]', content, flags=re.IGNORECASE|re.DOTALL)

for t in titles:
    # Clean up title
    t = t.replace('\n', ' ').strip().replace('{', '').replace('}', '')
    print(t)
