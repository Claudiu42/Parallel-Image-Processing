import re

with open('teza.tex', 'r') as f:
    lines = f.readlines()

# Identify the block of dump (lines 295 to 360 are roughly where it is)
# Let's find exactly the lines to delete
new_lines = []
deleted_refs = []
for i, line in enumerate(lines):
    if line.strip().startswith("Detaliile vizuale și arhitecturale pot fi analizate în Figura"):
        # extract the label
        m = re.search(r'\\ref\{(.*?)\}', line)
        if m:
            deleted_refs.append(m.group(1))
        continue
    new_lines.append(line)

lines = new_lines

# Now we have deleted the block. Let's insert the references before their respective figures.
# We will iterate backwards or use a second pass.
out_lines = []
i = 0
while i < len(lines):
    line = lines[i]
    if "\\begin{figure" in line:
        # scan ahead to find the label
        label_name = None
        for j in range(i, min(i+30, len(lines))):
            m = re.search(r'\\label\{(fig:.*?)\}', lines[j])
            if m:
                label_name = m.group(1)
                break
        
        if label_name and label_name in deleted_refs:
            # Insert the sentence before the figure
            out_lines.append(f"Detaliile vizuale și arhitecturale pot fi analizate în Figura \\ref{{{label_name}}}.\n\n")
    
    out_lines.append(line)
    i += 1

with open('teza.tex', 'w') as f:
    f.writelines(out_lines)

print(f"Deleted {len(deleted_refs)} references and reinserted them near their figures.")
