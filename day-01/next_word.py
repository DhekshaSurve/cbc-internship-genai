# day-01/next_word.py  - run:  python day-01/next_word.py
# What a language model does, in 30 lines: split text into tokens, count what comes next, predict the next word.
import re, pathlib
from collections import Counter, defaultdict
text = " ".join(p.read_text() for p in sorted(pathlib.Path("data/handbook").glob("*.md")))
tokens = re.findall(r"[a-z0-9]+|[.,]", text.lower())
print("Documents:", len(list(pathlib.Path("data/handbook").glob("*.md"))), "| tokens:", len(tokens), "| different tokens:", len(set(tokens)))
print("Most common words:", [w for w, _ in Counter(t for t in tokens if len(t) > 3).most_common(5)])
nxt = defaultdict(Counter)
for a, b in zip(tokens, tokens[1:]): nxt[a][b] += 1
print("After 'the', the model has seen:", nxt["the"].most_common(3))
w, out = "library", ["library"]
for _ in range(7):
    w = nxt[w].most_common(1)[0][0]; out.append(w)
print("Always pick the top word:", " ".join(out))
print("Real LLMs do the same with billions of examples, and look at the whole sentence, not just one word.")
