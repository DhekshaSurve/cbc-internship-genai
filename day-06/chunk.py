# day-06/chunk.py  - run:  python day-06/chunk.py
# Chunking: long documents are cut into small overlapping pieces, so search finds the exact part and the model reads less.
import json, pathlib, re
SIZE, OVERLAP = 120, 40     # characters per chunk, characters shared with the next chunk
def chunks(text, size=SIZE, overlap=OVERLAP):
    text = re.sub(r"\s+", " ", text).strip(); out, i = [], 0
    while i < len(text):
        end = min(len(text), i + size)
        if end < len(text):                 # cut at the last space, never in the middle of a word
            end = text.rfind(" ", i, end) if text.rfind(" ", i, end) > i else end
        out.append(text[i:end].strip())
        if end >= len(text): break
        i = max(end - overlap, i + 1)
    return out
allc = []
for p in sorted(pathlib.Path("data/handbook").glob("*.md")):
    body = "\n".join(l for l in p.read_text().splitlines() if not l.startswith("#"))
    for n, c in enumerate(chunks(body)): allc.append({"id": f"{p.stem}-{n}", "doc": p.name, "text": c})
print("Chunks:", len(allc), "| longest:", max(len(c["text"]) for c in allc), "chars")
per = {}
for c in allc: per[c["doc"]] = per.get(c["doc"], 0) + 1
print("Per document:", per)
print("Example:", allc[0]["id"], "->", allc[0]["text"][:90])
json.dump(allc, open("data/chunks.json", "w"), indent=1)
print("Saved data/chunks.json")
