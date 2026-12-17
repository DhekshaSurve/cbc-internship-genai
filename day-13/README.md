# Day 13: Project: an agent with a tool

What I built: ...

What it printed: ...

What I learned: ...

![output](output_day13.png)

> How: open Day 13 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day13.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- An agent picks the right tool for the question
- Guardrails run before anything else
- Serve it as an API with Flask

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p project day-13` (it is fine if it is already there).
3. Make the file `project/app.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== project/app.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `project/app.py`. Colab: start a new cell with the line `%%writefile project/app.py`, paste the script under it and run the cell.
4. Make the file `day-13/try_agent.py`: in VS Code press File > New File, paste the part of the Script above from the line `# ===== day-13/try_agent.py =====` down to the next `# =====` line, press Ctrl + S (Mac: Cmd + S) and save it as `day-13/try_agent.py`. Colab: start a new cell with the line `%%writefile day-13/try_agent.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-13/try_agent.py`. Colab: `!python day-13/try_agent.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day13.png`.
7. Make project/app.py from the script and day-13/try_agent.py.
8. Run: `python day-13/try_agent.py`, then `python project/app.py` and try it with Thunder Client or curl.
9. Finish `day-13/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day13.png` and add the line `![output](output_day13.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 13: Project: an agent with a tool"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-13 and check your files are there. Copy that address, paste it in the Day 13 box below and press Send. Day 14 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Build /ask: guardrails, then a fee calculator tool or the handbook, and try 5 questions plus an empty one.

## Run
```
python day-13/try_agent.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
