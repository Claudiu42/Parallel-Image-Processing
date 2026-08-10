import re

with open('documentatie/Documentatie_latex/teza.tex', 'r') as f:
    text = f.read()

# Pattern replacements to be safe with line breaks
text = re.sub(r'Mai mult,', r'De asemenea,', text)
text = re.sub(r'În concluzie,', r'Așadar,', text)
text = re.sub(r'robustețe', r'stabilitate', text)
text = re.sub(r'robuste\b', r'stabile', text)
text = re.sub(r'robust\b', r'stabil', text)
text = re.sub(r'---', r'-', text) # Remove em-dashes if they are standalone, or just replace with single dash. Let's look for ` --- `
text = re.sub(r' --- ', r' - ', text)

with open('documentatie/Documentatie_latex/teza.tex', 'w') as f:
    f.write(text)
