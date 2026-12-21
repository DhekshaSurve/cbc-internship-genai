# Day 3: Call an LLM API safely

What I built: Created day-03/call_llm.py, a Python program that demonstrates how to connect to an LLM API. It includes an offline stub, API authentication, timeout handling, retries and error handling.

What it printed: Mode: stub
Answer: [offline stub] I would answer: 'What is the late fee?'...
Key read from the environment: no key set (that is fine for today)

What I learned:
How Python communicates with an LLM using an API.

How to read API credentials using environment variables.

How functions, conditions, loops and exception handling work together.

How retry mechanisms and timeouts handle API failures.

Why API keys should never be hardcoded or exposed in files

![output](output_day3.png)

> How: open Day 3 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day3.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- The key lives in an environment variable, never in code or GitHub
- Timeouts and retries with waits for busy servers (429, 5xx)
- A stub lets your code run with no key

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-03` (it is fine if it is already there).
3. Make the file `day-03/call_llm.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-03/call_llm.py`. Colab: start a new cell with the line `%%writefile day-03/call_llm.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-03/call_llm.py`. Colab: `!python day-03/call_llm.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day3.png`.
6. Make day-03/call_llm.py and run it (with no key it uses the offline stub).
7. Optional: get a free API key from a provider, set LLM_API_URL, LLM_API_KEY and LLM_MODEL, and run again.
8. Check: is your key anywhere in your files? It must not be..
9. Finish `day-03/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day3.png` and add the line `![output](output_day3.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 3: Call an LLM API safely"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-03 and check your files are there. Copy that address, paste it in the Day 3 box below and press Send. Day 4 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Write ask() that reads the key from the environment, retries with waits, has a timeout and falls back to a stub.

## Run
```
python day-03/call_llm.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
