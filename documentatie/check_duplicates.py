import re

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/teza.tex', 'r') as f:
    lines = f.readlines()

# check for identical consecutive lines or lines appearing multiple times
seen = {}
for i, line in enumerate(lines):
    line_clean = line.strip()
    if len(line_clean) > 50 and not line_clean.startswith('%') and not line_clean.startswith('\\'):
        if line_clean in seen:
            print(f"DUPLICATE FOUND: Line {i+1} duplicates line {seen[line_clean]+1}")
            print(f"Text: {line_clean}")
        else:
            seen[line_clean] = i

# Check for TODOs
for i, line in enumerate(lines):
    if 'TODO' in line or 'FIXME' in line or 'TBD' in line:
        print(f"TODO/FIXME at line {i+1}: {line.strip()}")

