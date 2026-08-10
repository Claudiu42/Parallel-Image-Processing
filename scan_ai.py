import re

with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    lines = f.readlines()

ai_patterns = [
    r"În era digitală",
    r"fără precedent",
    r"provocare majoră",
    r"Mai mult,",
    r"Mai mult decât atât",
    r"În concluzie,",
    r"robust",
    r"robustețe",
    r"robuste",
    r"este demn de",
    r"În esență",
    r"joacă un rol",
    r"Odată cu",
    r"totodată",
    r"—",
    r"---",
    r"nucleul practic",
    r"nu doar că",
    r"Este esențial",
    r"crucial",
    r"sine qua non",
    r"paradigma",
]

found = []
for i, line in enumerate(lines):
    for p in ai_patterns:
        if re.search(p, line, re.IGNORECASE):
            found.append(f"Line {i+1} [{p}]: {line.strip()[:80]}")

for f in found:
    print(f)
