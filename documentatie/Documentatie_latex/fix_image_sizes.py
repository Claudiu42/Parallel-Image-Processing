import re

with open('teza.tex', 'r') as f:
    content = f.read()

# Match \includegraphics[width=0.XX\textwidth]{...} and replace 0.75, 0.85, 0.9, 0.95 with 0.65
content = re.sub(r'width=0\.[789][05]?\\textwidth', r'width=0.65\\textwidth', content)

# Check if there's any width=1\textwidth or similar
content = re.sub(r'width=1\.0\\textwidth', r'width=0.65\\textwidth', content)
content = re.sub(r'width=\\textwidth', r'width=0.65\\textwidth', content)

with open('teza.tex', 'w') as f:
    f.write(content)

print("Images resized successfully.")
