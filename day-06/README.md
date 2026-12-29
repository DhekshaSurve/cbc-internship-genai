# Day 6: Chunking documents

What I built:

- Created `day-06/chunk.py` to split handbook documents into smaller chunks.
- Used 220-character chunks with 40-character overlap.
- Saved chunks in `data/chunks.json`.

What it printed:

- Total number of chunks.
- Longest chunk length.
- Chunks per document.
- Example chunk and its ID.
- Confirmation: `Saved data/chunks.json`.

What I learned:

- Chunking, chunk size and overlap.
- Cleaning text using `re.sub()` and `strip()`.
- Using `rfind()` to avoid breaking words.
- Saving chunk data in JSON.
- How chunking supports RAG-based applications.

![output](output_day6.png)

> How: open Day 6 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day6.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Models read a limited window: send only what matters
- Chunk size and overlap
- Never cut in the middle of a word

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-06` (it is fine if it is already there).
3. Make the file `day-06/chunk.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-06/chunk.py`. Colab: start a new cell with the line `%%writefile day-06/chunk.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-06/chunk.py`. Colab: `!python day-06/chunk.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day6.png`.
6. When you run it, it saves data/chunks.json (Days 7 to 9 use it).
7. Try SIZE = 120: how many chunks now?
8. Finish `day-06/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day6.png` and add the line `![output](output_day6.png)`.
9. Save it on GitHub: `git add .` then `git commit -m "Day 6: Chunking documents"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
10. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-06 and check your files are there. Copy that address, paste it in the Day 6 box below and press Send. Day 7 opens at once.
11. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Cut the handbook into chunks of about 220 characters with 40 characters of overlap, and save them with an id and the source file.

## Run
```
python day-06/chunk.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
