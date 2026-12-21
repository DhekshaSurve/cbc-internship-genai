# day-03/call_llm.py  - run:  python day-03/call_llm.py
# Calling an LLM API the safe way: the key comes from an environment variable, a timeout, retries, and an offline stub
# so your code still runs without a key. Works with any chat API that takes {"model", "messages"} (many free tiers do).
import os, time, json
import requests

URL = os.environ.get("LLM_API_URL", "")       # for example the chat completions URL of your provider
KEY = os.environ.get("LLM_API_KEY", "")       # never write the key in code or commit it
MODEL = os.environ.get("LLM_MODEL", "")

def offline_stub(messages):
    q = messages[-1]["content"]
    return f"[offline stub] I would answer: '{q[:40]}'. Set LLM_API_URL, LLM_API_KEY and LLM_MODEL to use a real model."

def ask(question, system="You are a helpful college help desk. Answer in one line.", tries=3):
    messages = [{"role": "system", "content": system}, {"role": "user", "content": question}]
    if not (URL and KEY and MODEL):
        return offline_stub(messages), "stub"
    for i in range(tries):
        try:
            r = requests.post(URL, headers={"Authorization": f"Bearer {KEY}"}, json={"model": MODEL, "messages": messages, "max_tokens": 200}, timeout=20)
            if r.status_code == 429 or r.status_code >= 500:
                time.sleep(2 ** i); continue          # busy: wait 1 s, 2 s, 4 s
            r.raise_for_status()
            return r.json()["choices"][0]["message"]["content"], "api"
        except requests.RequestException as e:
            last = str(e); time.sleep(2 ** i)
    return "Sorry, the AI is busy. Please try again.", "failed"

answer, how = ask("What is the late fee?")
print("Mode:", how)
print("Answer:", answer)
print("Key read from the environment:", "yes" if KEY else "no key set (that is fine for today)")
