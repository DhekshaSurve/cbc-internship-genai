# Day 1: How a language model works

What I built: A simple Python language model that reads handbook documents and predicts the next word.

What it printed: 8 documents, 488 tokens, 211 unique tokens, common words and a generated sentence starting with "library".

What I learned: I learned how text is broken into tokens, how words are counted and how a model predicts the next word. I also understood that real LLMs use much more context to generate meaningful responses.

![output](output_day1.png)

> How: open Day 1 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day1.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Text becomes tokens (word pieces)
- A model predicts the next token from what came before
- Bigger models look at the whole text, not one word

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Not done Day 0 yet? Do it first (open Day 0 above): your repo `cbc-internship-genai` must be on GitHub before you start.
3. Make the folder: `mkdir -p day-01` (it is fine if it is already there).
4. Make the file `day-01/next_word.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-01/next_word.py`. Colab: start a new cell with the line `%%writefile day-01/next_word.py`, paste the script under it and run the cell.
5. Run it from the repo folder: `python day-01/next_word.py`. Colab: `!python day-01/next_word.py`.
6. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day1.png`.
7. Make YOUR practice data: in the top folder of your repo run `python make_my_data.py` your set number (it is in your classroom) (in Colab: !`python make_my_data.py` your set number (it is in your classroom)). It fills data/ with the numbers of your set, so your answers are your own.
8. Change the start word to 'library' and run again. Write the result in README.
9. Finish `day-01/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day1.png` and add the line `![output](output_day1.png)`.
10. Save it on GitHub: `git add .` then `git commit -m "Day 1: How a language model works"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
11. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-01 and check your files are there. Copy that address, paste it in the Day 1 box below and press Send. Day 2 opens at once.
12. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Count the tokens in the college handbook, find what follows 'the', and generate 8 words by always picking the most likely next word.

## Run
```
python day-01/next_word.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
