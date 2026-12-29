# Day 7: RAG: retrieve, then generate

What I built: A basic RAG system that retrieves relevant text chunks and prepares a prompt for an LLM.

What it printed: The top 2 matching chunk IDs, their similarity scores, and the final prompt containing the retrieved context and question.

What I learned: How RAG works by combining retrieval and generation, using TF-IDF and cosine similarity to find relevant information and provide context to an LLM.

![output](output_day7.png)

> How: open Day 7 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day7.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Find the right chunks first
- Give the model ONLY that context and ask it to cite
- Smaller prompt = cheaper, faster, fewer made-up answers

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-07` (it is fine if it is already there).
3. Make the file `day-07/rag.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-07/rag.py`. Colab: start a new cell with the line `%%writefile day-07/rag.py`, paste the script under it and run the cell.
4. Run Day 6 first (data/chunks.json). Make day-07/rag.py and run it.
5. Run it from the repo folder: `python day-07/rag.py`. Colab: `!python day-07/rag.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day7.png`.
7. Optional: send the printed prompt to a model with your Day 3 ask().
8. Finish `day-07/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day7.png` and add the line `![output](output_day7.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 7: RAG: retrieve, then generate"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-07 and check your files are there. Copy that address, paste it in the Day 7 box below and press Send. Day 8 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Retrieve the 2 best chunks for a question and build the prompt with the context, the ids to cite and the 'I do not know' rule.

## Run
```
python day-07/rag.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
