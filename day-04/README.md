# Day 4: Embeddings and similarity

What I built:

I built a text similarity program using TF-IDF and cosine similarity. It converts sentences into numerical vectors and compares them to find similar sentences. I also added a sentence with the same meaning as the first sentence but different words.

What it printed:

- Each sentence was converted into a vector of 22 numbers.
- Sentence 1 vs 2: 0.41
- Sentence 1 vs 3: 0.19
- Sentence 1 vs 4: 0.13

It also identified the closest matching sentence to the given question about hostel return timings.

What I learned:

I learned how TF-IDF converts text into numerical vectors and how cosine similarity measures the similarity between sentences. I also understood that TF-IDF mainly matches words, whereas neural embeddings can capture meaning even when different words are used.

![output](output_day4.png)

> How: open Day 4 in your ByteClass classroom and do its 5 steps, all in the browser. Fill the 3 lines above. Upload your screenshot as output_day4.png (that exact name) so the picture line shows it.

---
<details><summary>Only if you use a laptop with Git (not needed in the browser)</summary>

## Learn
- Text becomes a vector of numbers
- Cosine similarity: 1 = same direction, 0 = nothing shared
- TF-IDF matches words; neural embeddings match meaning

## Steps
1. Open your repo folder. Laptop: open Git Bash (Windows) or Terminal (Mac / Linux) and run `cd cbc-internship-genai` then `git pull`. Colab: in a cell run `!git clone https://github.com/<your-username>/cbc-internship-genai.git` (first time only), then `%cd cbc-internship-genai` and `!git pull`; in Colab put `!` before every command below.
2. Make the folder: `mkdir -p day-04` (it is fine if it is already there).
3. Make the file `day-04/similarity.py`: in VS Code press File > New File, paste the whole Script above, press Ctrl + S (Mac: Cmd + S) and save it as `day-04/similarity.py`. Colab: start a new cell with the line `%%writefile day-04/similarity.py`, paste the script under it and run the cell.
4. Run it from the repo folder: `python day-04/similarity.py`. Colab: `!python day-04/similarity.py`.
5. Read what it prints. No red error? Good. Take a screenshot of the output (Windows: Win + Shift + S, Mac: Cmd + Shift + 4) and save it as `output_day4.png`.
6. Add a sentence that means the same as sentence 1 with different words. What score does it get, and why?
7. Finish `day-04/README.md`: 3 short lines (what you built, what it printed, one thing you learned) plus your answers to the steps above. Save the screenshot in the same folder as `output_day4.png` and add the line `![output](output_day4.png)`.
8. Save it on GitHub: `git add .` then `git commit -m "Day 4: Embeddings and similarity"` then `git push`. (No Git on this computer? On your repo page press Add file > Upload files, drop the files into the right folder and press Commit changes.)
9. Open https://github.com/<your-username>/cbc-internship-genai/tree/main/day-04 and check your files are there. Copy that address, paste it in the Day 4 box below and press Send. Day 5 opens at once.
10. Stuck? `ModuleNotFoundError` = run `pip install -r requirements.txt`. `python: command not found` = use `python3`. `No such file or directory` / `FileNotFoundError` = you are not in the repo folder: run `cd cbc-internship-genai` first. Still stuck: ask in the class Q&A with a screenshot.

## Task
Turn 4 sentences into TF-IDF vectors, compare sentence 1 with the others and find the closest sentence to a question.

## Run
```
python day-04/similarity.py
```

Put your work in this folder, push, and send the folder link in ByteClass.

</details>
