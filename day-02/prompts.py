# day-02/prompts.py  - run:  python day-02/prompts.py
# Prompt basics: a good prompt has a role, a task, context, a format and an example. Score prompts and fill a template.
import re
CHECKS = {"role": r"\byou are\b", "task": r"\b(answer|write|list|explain|summari[sz]e|classify)\b", "context": r"\b(context|use only|from the text|handbook)\b",
          "format": r"\b(bullet|json|table|one line|in \d+ words|steps)\b", "example": r"\b(example|e\.g\.|for instance)\b"}
def score(p): return [k for k, rx in CHECKS.items() if re.search(rx, p, re.I)]
prompts = {
    "weak": "tell me about hostel",
    "better": "You are a college help desk. Answer the student's question about the hostel in one line.",
    "best": "You are a college help desk. Use only the handbook text below as context. Answer in 2 bullet points. "
            "If the text does not say, reply 'I do not know'. Example: Q: Library hours? A: - 8 AM to 10 PM on weekdays",
    "You are a college librarian. Use only the library handbook as context. Explain the library rules in 5 bullet points. Example: If the library closes at 5 PM, students must leave before 5 PM."
}
for name, p in prompts.items():
    s = score(p); print(f"{name:6} {len(s)}/5 {s}  | about {round(len(p.split()) * 1.3)} tokens")
TEMPLATE = "You are a college help desk. Use only this context:\n{context}\nQuestion: {question}\nAnswer in one line."
filled = TEMPLATE.format(context="In-time is 9:30 PM on weekdays.", question="When must I be back on a Monday?")
print("--- filled template ---\n" + filled)
