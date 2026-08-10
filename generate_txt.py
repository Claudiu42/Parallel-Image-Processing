import re

def clean_latex(text):
    # Remove comments
    text = re.sub(r'%.*?\n', '\n', text)
    
    # Remove preamble
    if r'\begin{document}' in text:
        text = text.split(r'\begin{document}')[1]
    if r'\end{document}' in text:
        text = text.split(r'\end{document}')[0]
        
    # Remove frontmatter/declarations up to Chapter 1
    if r'\chapter*{Introducere}' in text:
        text = text.split(r'\chapter*{Introducere}')[1]
        text = "Introducere\n\n" + text
        
    # Remove math blocks
    text = re.sub(r'\$\$.*?\$\$', '', text, flags=re.DOTALL)
    text = re.sub(r'\$.*?\$', '', text)
    text = re.sub(r'\\begin\{equation\}.*?\\end\{equation\}', '', text, flags=re.DOTALL)
    
    # Remove code blocks
    text = re.sub(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', '', text, flags=re.DOTALL)
    
    # Remove figures and tables
    text = re.sub(r'\\begin\{figure\}.*?\\end\{figure\}', '', text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{table\}.*?\\end\{table\}', '', text, flags=re.DOTALL)
    
    # Remove citations and references
    text = re.sub(r'\\cite\{.*?\}', '', text)
    text = re.sub(r'\\ref\{.*?\}', '', text)
    text = re.sub(r'\\label\{.*?\}', '', text)
    
    # Replace chapter and section commands with their content
    text = re.sub(r'\\chapter\*?\{([^}]+)\}', r'\n\n\1\n\n', text)
    text = re.sub(r'\\section\*?\{([^}]+)\}', r'\n\1\n', text)
    text = re.sub(r'\\subsection\*?\{([^}]+)\}', r'\n\1\n', text)
    
    # Remove other latex commands but keep their content where appropriate
    text = re.sub(r'\\textbf\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\textit\{([^}]+)\}', r'\1', text)
    text = re.sub(r'\\texttt\{([^}]+)\}', r'\1', text)
    
    # Remove all remaining latex commands
    text = re.sub(r'\\[a-zA-Z]+\*?\{.*?\}', '', text) 
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    
    # Clean up empty lines and excess whitespace
    text = re.sub(r'\n{3,}', '\n\n', text)
    text = re.sub(r' +', ' ', text)
    
    return text.strip()

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    raw_text = f.read()

clean_text = clean_latex(raw_text)

with open('Chiru_Claudiu_Marian_Turnitin.txt', 'w', encoding='utf-8') as f:
    f.write(clean_text)
