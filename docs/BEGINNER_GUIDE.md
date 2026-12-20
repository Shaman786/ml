# My first machine learning project

**Six classes for second-year students. No previous Python experience needed.**

[Open in Colab](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/01_ml_basics.ipynb) · [View the notebook](../notebooks/01_ml_basics.ipynb) · [Run on your computer](../README.md#local-setup)

## Start with one student

Write **5, 6, 6** on the board. These are the first student's three maths grades out of 20. Cover the last 6. Ask the class what they know, what they need to predict and when the last grade becomes available.

Uncover the last 6. Our pass mark is 10, so the correct answer for this student is Fail. The model will learn from many examples where we already know the answer.

## How to teach the six lessons

For a 50-minute class, spend 5 minutes on the opening question, 15 minutes running examples, 20 minutes letting students change and explain code, and 10 minutes checking answers. Ask students to predict each output before pressing **Shift + Enter**.

| Class | Opening question | What students practise | Exit task |
|---|---|---|---|
| 1. Python and DataFrames | What does one row mean? | Store a mark in a variable, print it, compare it with 10, read a CSV and select columns. | Show two students and explain the difference between a row and a column. |
| 2. Data quality and initial exploration | Are zero hours and unknown hours the same? | Count missing values, flag impossible numbers, check repeated rows and read a bar chart. | Find all attendance values over 100 in the practice file. |
| 3. Prepare for ML | What can we know after exam two? | Choose features, split, explore training groups, construct a change score, encode and scale. | Explain why G3 leaks the answer and scale one mark. |
| 4. Train and test | Can we beat always predicting Pass? | Fit a classifier, check mistakes and compare rules. | Calculate accuracy from the four counts below. |
| 5. Feature engineering | Would more clues always help? | Rank clues, check overlap and compare validation scores. | Explain why two useful columns can repeat information. |
| 6. Hypotheses and probability | Does knowing G2 change the chance of passing? | Compare counts, test independence and reverse a conditional probability. | Explain an association and one limitation. |

### How to fit the demonstrations into six classes

Use the [44-topic map](BEGINNER_COVERAGE.md) to locate examples. Run the notebook before class. Let students read the saved outputs during the 15-minute demonstration, then work on the simpler exercise. Use the same notebook across classes. After a restart, run the previous cells before continuing.

- **Class 1** — Cover the final mark. Ask which learning type uses known answers and how we would measure success.
- **Class 2** — Compare individual hours with averages of 30. The spread drops from 4.72 to 0.87 hours. Ask which histogram shows group averages.
- **Class 3** — Reserve the test rows before learning averages. Write the hypothesis before showing the two pass rates. Draw a line from the training scale to both sets.
- **Class 4** — Compare the shallow tree (93.0% validation) with the unrestricted tree (91.5%). Use the bootstrap example to discuss changing predictions. Only three records match the example, so their rate is a weak estimate. End with the regression error of 1.31 marks on average.
- **Class 5** — Show the two compressed columns. PCA and SVD retain 78.2% of variation. LDA uses the final grade bands. Ask whether a silhouette of 0.38 proves that three real student types exist. It does not.
- **Class 6** — Trace 197 students through two denominators. Compare the two-clue Bayes estimate (97.3%) with Naive Bayes (97.4%). For three classes, validation accuracy is 74.0% against 48.1% for the baseline. Draw the two network routes and add their probabilities (87.4% compared with 89.5% by direct counting).

The goal in six periods is to interpret every example and run the main workflow. Writing each advanced algorithm independently takes additional practice.

## Answer key for the instructor

1. **Read the data.** The maths file has 395 rows and 33 columns. Showing the first two rows leaves all 395 in memory.
2. **Clean the practice file.** There are 1,995 missing study times and 941 negative times. Marking the negative times as missing gives 2,936 unknowns. The expression `(practice["Attendance Rate"] > 100).sum()` gives 4,137. A score of zero is possible.
3. **Select inputs.** The four clues are G1, G2, past failures and participation in activities. There are 316 training rows and 79 test rows. At enrolment neither exam mark is available.
   **Scale a mark.** The first training G2 mark is 9. Its standardized value is about −0.47. It lies a little less than half a standard deviation below the training mean.
4. **Read the model's mistakes.** Use the table below. Cover the totals and let students fill them in.
5. **Choose a feature.** G2 ranks first. One feature gives 93.0% mean validation accuracy against 91.5% with four in this experiment. LDA uses labels to find directions.
6. **Test a hypothesis.** In the training set, 15 of 112 students below 10 on G2 passed the final. Among those at or above 10, 197 of 204 passed. The difference is about 83.2 percentage points. The chi-square test gives a p-value below 0.05. The data support an association. They cannot tell us whether changing an earlier grade would cause a student to pass.

### Class 4 board exercise

| Actual outcome | Predicted Fail | Predicted Pass | Total |
|---|---:|---:|---:|
| Fail | 23 | 3 | 26 |
| Pass | 7 | 46 | 53 |
| Total | 30 | 49 | 79 |

- The model got **23 + 46 = 69** right. Its accuracy was **69 ÷ 79 = 87.3%**.
- Always guessing Pass got **53 ÷ 79 = 67.1%** right.
- If the tutor offers help only to predicted failures, **3 students who eventually failed** would be missed. The model also flagged 7 students who eventually passed.

Ask the class which mistake matters more for a tutor with limited time. A good answer explains the consequences of both errors.

## Five-class option

Combine Classes 1 and 2. Run the first row example and the missing-hours check together. Assign the attendance check and age chart for practice. Keep the remaining four classes separate so students have time to work through the model and the hypothesis test.

For further study, the [full syllabus notebook](../notebooks/student_performance_ml.ipynb) explores the same topics in more detail.
