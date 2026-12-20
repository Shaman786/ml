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
| 3. Feature selection and splitting | What can we know after exam two? | Choose four inputs, create the answer column and reserve 20% of the rows for testing. | Explain why G3 would give away the answer. |
| 4. Exploration after selection and preparation | How do we turn yes and no into numbers? | Compare two training groups, encode a text field and standardize marks. | Calculate one scaled mark and check it against Python. |
| 5. Training, testing and evaluation | Can the model beat always predicting Pass? | Fit a classifier, predict unseen outcomes and count correct and incorrect answers. | Calculate accuracy from the four counts below. |
| 6. Hypothesis testing | Is the difference between the two groups consistent with chance alone? | State two hypotheses, read expected counts, interpret a p-value and measure the difference in pass rates. | Give one conclusion and one limitation in plain English. |

The test rows are set aside in Class 3. In Class 4 the training rows alone determine the averages and spreads. The test students never help set the scale used to evaluate them.

## Answer key for the instructor

1. **Read the data.** The maths file has 395 rows and 33 columns. Showing the first two rows leaves all 395 in memory.
2. **Clean the practice file.** There are 1,995 missing study times and 941 negative times. Marking the negative times as missing gives 2,936 unknowns. The expression `(practice["Attendance Rate"] > 100).sum()` gives 4,137. A score of zero is possible.
3. **Select inputs.** The four clues are G1, G2, past failures and participation in activities. There are 316 training rows and 79 test rows. At enrolment neither exam mark is available.
4. **Scale a mark.** The first training G2 mark is 9. Its standardized value is about −0.47. It lies a little less than half a standard deviation below the training mean.
5. **Read the model's mistakes.** Use the table below. Cover the totals and let students fill them in.
6. **Test a hypothesis.** In the training set, 15 of 112 students below 10 on G2 passed the final. Among those at or above 10, 197 of 204 passed. The difference is about 83.2 percentage points. The chi-square test gives a p-value below 0.05. The data support an association. They cannot tell us whether changing an earlier grade would cause a student to pass.

### Class 5 board exercise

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

For further study, the [full syllabus notebook](../notebooks/student_performance_ml.ipynb) adds cross-validation, feature extraction, Bayesian models and the rest of Units I and II.
