import sys

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'r', encoding='utf-8') as f:
    lines = f.readlines()

brace_count = 0
for i, line in enumerate(lines):
    # Ignore comments
    if line.strip().startswith('%'):
        continue
    
    for char in line:
        if char == '{':
            brace_count += 1
        elif char == '}':
            brace_count -= 1
            if brace_count < 0:
                print(f"Error: Too many closing braces at line {i+1}")
                brace_count = 0
                
    if brace_count == 0 and line.strip() == '}':
        # Entry closed
        pass

if brace_count > 0:
    print(f"Error: Unclosed braces at end of file. Count: {brace_count}")
else:
    print("Brace matching seems okay.")
