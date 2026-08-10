import re

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    text = f.read()

systems = ['Celery', 'Redis', 'FastAPI', 'React', 'Docker', 'Dask', 'Ray', 'RabbitMQ']

for system in systems:
    matches = re.findall(r'.{0,40}\b' + system + r'\b.{0,60}', text)
    print(f"\n--- System: {system} ---")
    for m in matches[:3]:
        print(m.replace('\n', ' '))
