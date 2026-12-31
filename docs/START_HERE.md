# CS405PC · Where to find everything for Units I and II

**For students** — [Open the six lessons in Google Colab](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/01_ml_basics.ipynb). This is the only link students need. Colab loads both datasets automatically when the relevant cells run. No local installation is needed.

**For the instructor** — Keep the [lesson plan and answer key](BEGINNER_GUIDE.md) open beside the notebook. It includes a [five-class option](BEGINNER_GUIDE.md#five-class-option) and a [worked example of the model’s mistakes](BEGINNER_GUIDE.md#class-4-board-exercise).

## Start the first class

1. Ask students to imagine a student who scored 5 and 6 out of 20 in the first two exams. Will they pass the final exam? The pass mark is 10.
2. In Colab, choose **File → Save a copy in Drive** to keep edits. Click **Connect** and press **Shift + Enter** to run one code box at a time.
3. Find the first student in the table. G1 and G2 are the earlier marks. G3 is the final mark. Reveal G3 and ask why the model must never see that column when predicting a pass.

## Find a lesson

All six classes are in [one notebook](../notebooks/01_ml_basics.ipynb). Open the table of contents in Colab’s left sidebar and select a class. After a fresh start, run the earlier cells first so the tables and calculations are available.

| Class | What to show | Question for students |
|---|---|---|
| 1 | Python basics, rows, columns and types of machine learning | What does one row represent? |
| 2 | Missing values, impossible entries, charts and probability distributions | Is zero study time the same as unknown study time? |
| 3 | Choose inputs, split the data, compare groups, encode text and scale marks | Why do we calculate the average using only training rows? |
| 4 | Train a model, test it, count mistakes and compare models | Can we beat always guessing Pass? |
| 5 | Select useful inputs and combine them with PCA, SVD and LDA | Do four clues work better than one? |
| 6 | Test a hypothesis and explore Bayes’ rule, Naive Bayes and belief networks | How does knowing the second mark change the chance of passing? |

To locate a specific syllabus term, open the [44-topic index](BEGINNER_COVERAGE.md) and search for it with **Ctrl + F** or **Cmd + F**. For example, PCA is in Class 5.

## Files for preparation and revision

| What you need | Where to find it |
|---|---|
| Practice with missing and invalid values | [40,000-row practice CSV](../data/student_performance_prediction.csv) |
| Train and test the prediction model | [395-student maths CSV](../data/student-mat.csv) |
| Understand the two separate datasets | [Dataset notes](../data/DATASET_PROFILE.md). Keep the two groups separate. |
| Explain a topic in more depth | [Full reference notebook in Colab](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/student_performance_ml.ipynb) and [reference topic index](COVERAGE.md) |
| Show a chart in a lecture | [Individual PNG figures](../outputs/figures/) |
| Read the reference lab offline | [Download the project ZIP](https://github.com/Shaman786/ml/archive/refs/heads/main.zip), extract it and open `reports/student_performance_ml.html` in a browser. |
| Run the lessons on a lab computer | [Python setup instructions](../README.md#local-setup). Open the extracted folder and run `py run.py` on Windows or `python3 run.py` on macOS or Linux. The first setup needs internet access. |
