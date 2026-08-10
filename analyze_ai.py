import re
import statistics
import math

def clean_latex(text):
    # Remove comments
    text = re.sub(r'%.*?\n', '\n', text)
    # Remove preamble
    if r'\begin{document}' in text:
        text = text.split(r'\begin{document}')[1]
    if r'\end{document}' in text:
        text = text.split(r'\end{document}')[0]
    # Remove math blocks
    text = re.sub(r'\$\$.*?\$\$', '', text, flags=re.DOTALL)
    text = re.sub(r'\$.*?\$', '', text)
    text = re.sub(r'\\begin\{equation\}.*?\\end\{equation\}', '', text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{lstlisting\}.*?\\end\{lstlisting\}', '', text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{figure\}.*?\\end\{figure\}', '', text, flags=re.DOTALL)
    text = re.sub(r'\\begin\{table\}.*?\\end\{table\}', '', text, flags=re.DOTALL)
    # Remove latex commands but keep their content where appropriate, or just strip completely
    text = re.sub(r'\\[a-zA-Z]+\*?\{.*?\}', '', text) 
    text = re.sub(r'\\[a-zA-Z]+', '', text)
    return text

with open('documentatie/Documentatie_latex/teza.tex', 'r', encoding='utf-8') as f:
    raw_text = f.read()

text = clean_latex(raw_text)

# Tokenize sentences
sentences = re.split(r'[.!?]+', text)
sentences = [s.strip() for s in sentences if len(s.strip()) > 10]

# Tokenize words
words = re.findall(r'\b[a-zA-ZăâîșțĂÂÎȘȚ\-]+\b', text.lower())
total_words = len(words)
total_sentences = len(sentences)

if total_sentences == 0:
    print("Error parsing text.")
    exit()

# Sentence lengths
sentence_lengths = [len(re.findall(r'\b[a-zA-ZăâîșțĂÂÎȘȚ\-]+\b', s)) for s in sentences]
sentence_lengths = [l for l in sentence_lengths if l > 0]
avg_sent_len = sum(sentence_lengths) / len(sentence_lengths)
stdev_sent_len = statistics.stdev(sentence_lengths) if len(sentence_lengths) > 1 else 0

# Fluff & AI markers
ai_markers = [
    "cu toate acestea", "de asemenea", "pe de altă parte", "în concluzie", "prin urmare", "așadar",
    "esențial", "fundamental", "crucial", "semnificativ", "extrem de", "fără precedent",
    "joacă un rol", "este important de", "trebuie subliniat", "oferă o perspectivă",
    "reprezintă o provocare", "în prezent", "se poate observa", "este implementat", "a fost dezvoltat",
    "robuste", "scalabilitate", "arhitectură", "paradigmatic", "vastă", "într-o manieră", "în mod eficient"
]

marker_counts = {}
for marker in ai_markers:
    count = len(re.findall(r'\b' + marker.replace(' ', r'\s+') + r'\b', text.lower()))
    if count > 0:
        marker_counts[marker] = count

total_markers = sum(marker_counts.values())
marker_density = (total_markers / total_words) * 1000  # markers per 1000 words

# Scoring logic (Heuristic based on typical GPT-4 outputs in Romanian)
# AI writes with avg sentence length ~ 20-25 words.
# AI writes with low standard deviation in sentence length (< 8). Humans vary a lot (short 3 word sentences, then long 40 word ones -> stdev > 10).
# AI has high marker density (> 15 per 1000 words).

ai_score = 0

# 1. Variance Check
if stdev_sent_len < 7: ai_score += 40
elif stdev_sent_len < 10: ai_score += 20
elif stdev_sent_len < 12: ai_score += 10
else: ai_score -= 10 # very human variance

# 2. Avg Length Check
if 18 <= avg_sent_len <= 26: ai_score += 20
elif avg_sent_len > 30: ai_score -= 10 # humans run on sentences

# 3. Marker Density
if marker_density > 20: ai_score += 40
elif marker_density > 15: ai_score += 25
elif marker_density > 10: ai_score += 10

ai_score = max(0, min(100, ai_score))

print(f"--- ANALIZĂ RAW ANTI-AI ---")
print(f"Total cuvinte procesate (fără cod/latex): {total_words}")
print(f"Total propoziții/fraze: {total_sentences}")
print(f"Lungime medie propoziție: {avg_sent_len:.1f} cuvinte (AI de obicei stă la 20-25)")
print(f"Deviația standard a lungimii (Varianța): {stdev_sent_len:.1f} (Sub 10 e stil AI robotizat, monoton. Peste 12 e uman, sacadat)")
print(f"Densitate expresii șablon/AI-isms: {marker_density:.1f} per 1000 cuvinte")
print("\nTop expresii 'suspecte' găsite:")
for m, c in sorted(marker_counts.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f" - '{m}': de {c} ori")

print(f"\nREZULTAT ESTIMAT:")
print(f"Probabilitate AI: ~{ai_score}%")
print(f"Probabilitate UMAN: ~{100 - ai_score}%")

