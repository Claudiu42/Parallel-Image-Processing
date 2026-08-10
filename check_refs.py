import re

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    text = f.read()

labels = re.findall(r'\\label\{([^}]+)\}', text)
refs = re.findall(r'\\ref\{([^}]+)\}', text)

print("Labels defined but not referenced:")
for label in labels:
    if label not in refs:
        print(f" - {label}")

print("\nRefs used but not defined:")
for ref in refs:
    if ref not in labels:
        print(f" - {ref}")
