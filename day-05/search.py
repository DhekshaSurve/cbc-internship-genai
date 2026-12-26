# day-05/search.py  - run:  python day-05/search.py
# Semantic search over the college handbook: one vector per line, the top 3 lines for a question, with the file name.
import pathlib, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
docs = [(p.name, line.strip()) for p in sorted(pathlib.Path("data/handbook").glob("*.md")) for line in p.read_text().splitlines() if line.strip() and not line.startswith("#")]
vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)); X = vec.fit_transform([t for _, t in docs])
def search(q, k=3):
    s = cosine_similarity(vec.transform([q]), X)[0]
    return [(round(float(s[i]), 2), docs[i][0], docs[i][1][:70]) for i in s.argsort()[::-1][:k]]
print("Lines indexed:", len(docs))
for q in sys.argv[1:] or ["how many books can I borrow", "fee for revaluation", "when is the tech fest"]:
    print(f"Q: {q}")
    for sc, f, t in search(q): print(f"   {sc:.2f} {f}: {t}")
