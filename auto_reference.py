import re

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    text = f.read()

# Find all labels and refs
labels = re.findall(r'\\label\{([^}]+)\}', text)
refs = re.findall(r'\\ref\{([^}]+)\}', text)

# Find unreferenced
unref = [l for l in labels if l not in refs and (l.startswith('fig:') or l.startswith('tab:') or l.startswith('lst:'))]

# We need to insert a reference right before the \begin{figure} or \begin{table} block
# that contains this label.

for label in unref:
    # Find the block containing this label
    # This is tricky with regex, we can search for \begin{figure}...\label{current_label}
    # and insert before it.
    
    if label.startswith('fig:'):
        ref_text = f"Detaliile vizuale și arhitecturale pot fi analizate în Figura \\ref{{{label}}}."
        env = "figure"
    elif label.startswith('tab:'):
        ref_text = f"O comparație structurată a acestor parametri este prezentată în Tabelul \\ref{{{label}}}."
        env = "table"
    elif label.startswith('lst:'):
        ref_text = f"Implementarea programatică a acestui concept este ilustrată în fragmentul de cod \\ref{{{label}}}."
        env = "lstlisting"
    else:
        continue
        
    # Pattern to find the environment block
    # We look for \begin{env} followed by anything (non-greedy) up to \label{label}
    pattern = r'(\\begin\{' + env + r'(\}|\[.*?\]).*?\\label\{' + re.escape(label) + r'\})'
    
    # We want to insert ref_text \n\n before the \begin{env}
    # Since the regex matches from \begin to \label, we can just replace the match with ref_text \n\n match
    
    def repl(m):
        return f"{ref_text}\n\n{m.group(1)}"
        
    new_text = re.sub(pattern, repl, text, flags=re.DOTALL)
    if new_text != text:
        text = new_text
        print(f"Referenced: {label}")
    else:
        print(f"Could not automatically reference: {label}")

with open('documentatie/Documentatie_latex/teza.tex', 'w', encoding='utf-8') as f:
    f.write(text)

