import re

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. We will use a regex to find all BibTeX blocks.
# A bibtex block starts with @<type>{<key>, and ends with } at the start of a line (usually).
# Since regex parsing of nested braces is hard, we can just find the keys and remove duplicates manually by removing the second occurrence.

# But there is a simpler way: let's just find the keys that are duplicated and remove the SECOND occurrence.
# The errors from Bibtex tell us exactly what the duplicated keys are! Or we can parse it dynamically.
seen_keys = set()
new_lines = []

# Let's split the file into entries by assuming entries start with @ and don't contain other @
# Wait, some text might have @. Better to parse it line by line.

lines = content.split('\n')
clean_lines = []
current_entry = []
current_key = None
in_entry = False
brace_level = 0

for line in lines:
    if line.strip().startswith('@'):
        in_entry = True
        brace_level = 0
        current_entry = []
        # extract key
        match = re.search(r'@.*?\{(.*?)\,', line)
        if match:
            current_key = match.group(1).strip()
        else:
            current_key = None
            
    if in_entry:
        current_entry.append(line)
        brace_level += line.count('{') - line.count('}')
        if brace_level <= 0 and current_entry:
            # End of entry
            if current_key:
                if current_key not in seen_keys:
                    seen_keys.add(current_key)
                    clean_lines.extend(current_entry)
            else:
                clean_lines.extend(current_entry)
            in_entry = False
            current_entry = []
            current_key = None
    else:
        if not current_entry:
            clean_lines.append(line)

with open('/home/claudiu/Licenta/documentatie/Documentatie_latex/referinte.bib', 'w', encoding='utf-8') as f:
    f.write('\n'.join(clean_lines))

print(f"Kept {len(seen_keys)} unique BibTeX entries.")
