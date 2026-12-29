# day-07/rag.py  - run:  python day-07/rag.py
# RAG = Retrieval-Augmented Generation: find the right chunks first, then give ONLY them to the model with the question.
import json, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
C = json.load(open("data/chunks.json"))          # made on Day 6
vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)); X = vec.fit_transform([c["text"] for c in C])
def retrieve(q, k=2):
    s = cosine_similarity(vec.transform([q]), X)[0]
    return [(float(s[i]), C[i]) for i in s.argsort()[::-1][:k]]
def build_prompt(q, hits):
    ctx = "\n".join(f"[{c['id']}] {c['text']}" for _, c in hits)
    return ("You are a college help desk. Answer ONLY from the context. Cite the [id] you used. "
            "If the context does not answer, say 'I do not know, please ask the office.'\n\nContext:\n" + ctx + f"\n\nQuestion: {q}\nAnswer:")
q = " ".join(sys.argv[1:]) or "What is the fine for a late library book?"
hits = retrieve(q)
for s, c in hits: print(f"retrieved {c['id']} (score {s:.2f})")
p = build_prompt(q, hits)
print("--- prompt sent to the model ---\n" + p)
print(f"--- prompt size: {len(p)} chars (the whole handbook is {sum(len(c['text']) for c in C)})")
