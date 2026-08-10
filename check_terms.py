import re

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    text = f.read()

terms = ['bottleneck', 'overhead', 'deadlock', 'worker', 'event-loop', 'frontend', 'backend', 'keypoint']

for term in terms:
    matches = re.findall(r'.{0,30}\b' + term + r'\b.{0,30}', text, flags=re.IGNORECASE)
    print(f"--- Term: {term} ({len(matches)} matches) ---")
    for m in matches[:5]:
        print(m.replace('\n', ' '))

