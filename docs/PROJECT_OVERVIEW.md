# CS405PC · Student performance prediction

**Units I and II · R25 B.Tech. CSE (Data Science) · Machine Learning**

A tutor has time to help a limited number of students. Can a model identify who might fail mathematics? How early in the term could the tutor use its predictions?

The project follows those questions through **12 notebook sections covering 44 syllabus topics**. Students clean real records, compare models, investigate what drives their predictions and calculate probabilities by hand and in Python.

## Where to start

Open the [offline HTML lab](../reports/student_performance_ml.html) to teach from the saved outputs. Each section link below opens the corresponding experiment. Use the [Jupyter notebook](../notebooks/student_performance_ml.ipynb) to change the code and rerun it.

**First time using Python?** Follow the [beginner class guide](BEGINNER_GUIDE.md) first. This document covers the full reference notebook.

To run locally, extract the complete ZIP and open a terminal in the folder containing [run.py](../run.py). Run `py run.py --reference` on Windows or `python3 run.py --reference` on macOS or Linux. The [Python setup guide](../README.md#local-setup) also gives manual venv and pip commands.

## Why the project uses two datasets

| Dataset | What it contains | What students investigate |
|---|---|---|
| [MAIN · Student performance](../data/student_performance_prediction.csv) | 40,000 rows and 7 columns, including study hours, attendance, previous grades and a pass label | How to handle missing and invalid measurements, and why a model can memorize training data yet perform near chance on new students |
| [COMP · UCI mathematics](../data/student-mat.csv) | 395 students and 33 columns, including first-period grade G1, second-period grade G2 and final grade G3 | How earlier marks affect prediction, which features matter and how to evaluate a model on held-out students |

The notebook keeps the cohorts separate. **MOD** means the dataset used for modeling, which is COMP in the supplied project. Student ID never enters a model. On MAIN, 38,000 records have a known outcome. The remaining 2,000 support the semi-supervised exercise.

On COMP, the same final grade supports three tasks. G3 and all labels derived from it are excluded from the predictors.

| Task | Prediction | Example for a student with G3 = 13 |
|---|---|---|
| Binary classification | Pass if G3 is at least 10 out of 20 | Pass |
| Multiclass classification | Low below 10, medium from 10 to 14, high from 15 to 20 | Medium |
| Regression | The numerical final grade | 13 |

## Unit I · Preparing and evaluating models

| Lab | What students do | What to look for |
|---|---|---|
| [§1 · Frame the problem](../reports/student_performance_ml.html#section-1) | Define task, experience and performance. Relate human learning to supervised, unsupervised, semi-supervised and reinforcement learning. | Compare a labeled classifier, self-training and KMeans. Discuss reinforcement learning through a tutoring example. |
| [§2 · Explore the data](../reports/student_performance_ml.html#section-2) | Identify data types and examine counts, histograms, box plots, missingness and correlations. | Find the complete identifier and the features with impossible values. |
| [§3 · Clean and preprocess](../reports/student_performance_ml.html#section-3) | Apply domain rules, detect outliers, mask known values to compare four imputers, encode categories and scale features. | Explain why an attendance rate of 150% needs correction and why a missing outcome should stay unknown. |
| [§4 · Train models](../reports/student_performance_ml.html#section-4) | Compare a majority baseline, logistic regression, a decision tree and kNN. Predict grades with linear regression and explore groups with KMeans. | Compare fit and prediction times for lazy and eager learners. |
| [§5 · Evaluate predictions](../reports/student_performance_ml.html#section-5) | Read confusion matrices, precision, recall, F1 and ROC curves. Examine grade errors, residuals and clustering scores. | The majority model scores 67.09% accuracy while missing all 26 failures in the test split. |
| [§6 · Test generalization](../reports/student_performance_ml.html#section-6) | Use five-fold cross-validation, learning curves, 200 bootstrap resamples and a bias–variance exercise. Compare tuning, class weights and scaling. | On MAIN, a deep tree reaches 99.89% training accuracy and only 51.01% test accuracy. |

## Unit II · Features, probability and Bayesian models

| Lab | What students do | What to look for |
|---|---|---|
| [§7 · Transform and construct features](../reports/student_performance_ml.html#section-7) | Apply log and Yeo–Johnson transforms, bin grades and construct features such as attendance-adjusted study hours. | Compare cross-validation scores before and after adding features. A new formula can add little predictive information. |
| [§8 · Extract features](../reports/student_performance_ml.html#section-8) | Compare principal component analysis (PCA) and linear discriminant analysis (LDA). Verify PCA using singular value decomposition (SVD). | PCA preserves variance. LDA uses grade bands to find directions that separate classes. |
| [§9 · Select features](../reports/student_performance_ml.html#section-9) | Measure relevance and redundancy, compare filter, wrapper and embedded methods, and repeat prediction without G1 and G2. | Compare the [same five folds](../reports/student_performance_ml.html#cell-70) with and without earlier grades. |
| [§10 · Work with probability](../reports/student_performance_ml.html#section-10) | Calculate joint and conditional probabilities, verify Bayes’ rule, fit discrete and continuous distributions, and examine covariance and correlation. | Use 2,000 sample means at each of three sample sizes to see the central limit theorem in action. |
| [§11 · Build Bayesian classifiers](../reports/student_performance_ml.html#section-11) | Estimate joint probabilities, implement categorical Naive Bayes, check it against scikit-learn and compare multiclass predictions. | Follow one student’s posterior calculation and see how Laplace smoothing prevents zero probabilities. |
| [§12 · Integrate the project](../reports/student_performance_ml.html#section-12) | Fit a Bayesian belief network, inspect its probability tables and query it. Compare complete pipelines using nested cross-validation. | Separate assumptions in the proposed graph from relationships supported by data. Check whether tuning improved accuracy. |

## What the results mean

| COMP experiment | Mean five-fold accuracy |
|---|---:|
| Always predict a pass | 67.09% |
| Logistic regression without G1 and G2 | 69.11% |
| Logistic regression with G1 and G2 | **92.66%** |
| Untuned decision tree | 86.08% |
| Tuned pipeline with constructed features and feature selection | 92.41% |
| PCA with Gaussian Naive Bayes | 83.29% |

**The timing of the decision matters.** Including earlier marks raised logistic regression accuracy by 23.5 percentage points on this cohort. A tutor can use G2 only after the second grading period. Even after removing both grades, fields such as accumulated absences need a timing check before anyone treats the result as an enrolment-time forecast.

The original MAIN file gives a useful second lesson. Gradient boosting averaged 50.07% against a 50.03% majority baseline. Students should be able to explain why that result gives little reason to use the model for outreach.

## Teaching in six classes

Allow 50–60 minutes per class for students familiar with basic Python and pandas. For a 55-minute session, spend 10 minutes on the question, 25 on a live demonstration, 15 on the exercise and 5 on discussion.

| Class | Sections | Student exercise |
|---|---|---|
| 1 · Frame and explore | Step 0, §§1–2 | Write the task, experience and performance measure. Identify one feature, one target and one field to exclude. |
| 2 · Clean the records | §3 | Compare imputer errors and explain why cleaning inputs leaves the majority baseline unchanged. |
| 3 · Evaluate models | §§4–6 | Count missed failures in the confusion matrices. Use the training and test scores to diagnose overfitting. |
| 4 · Build representations | §§7–8 | Compare two-dimensional PCA and LDA plots. Explain why high variance need not separate grade bands. |
| 5 · Select features and estimate probabilities | §§9–10 | Calculate the accuracy change after removing both grades. Reverse a conditional probability and identify the new denominator. |
| 6 · Make Bayesian predictions | §§11–12 | Reproduce one posterior, change the network evidence and justify a model choice for the tutor. |

## Teaching in five classes

Use the saved plots for longer experiments and run selected cells live. Ask students to read the dataset profile before the first class.

| Class | Sections | Live demonstration |
|---|---|---|
| 1 | Step 0, §§1–3 | Follow an invalid measurement from detection through preprocessing. |
| 2 | §§4–6 | Compare the majority classifier with a trained model, then diagnose the deep tree on MAIN. |
| 3 | §§7–9 | Compare PCA and LDA, then remove G1 and G2 and interpret the score change. |
| 4 | §10 | Verify Bayes’ rule by counting records and compare sample means for sizes 5, 30 and 100. |
| 5 | §§11–12 | Demonstrate smoothing, query the belief network and interpret the final model comparison. |

## Project files

| File | Purpose |
|---|---|
| [Launcher](../run.py) and [requirements](../requirements.txt) | Create the Python environment, install packages and open Jupyter |
| [README.md](../README.md) | Environment setup, run commands, dataset sources and assumptions |
| [COVERAGE.md](COVERAGE.md) | All 24 Unit I and 20 Unit II topics mapped to notebook cells and visible evidence |
| [Dataset profile](../data/DATASET_PROFILE.md) | Column roles, missing counts, invalid values and target definitions |
| [Figure folder](../outputs/figures/) | 26 PNGs for classroom discussion or slides |
| [Export script](../scripts/export_html.py) | Regenerates the offline HTML with section links and expandable code |
| [Verification script](../scripts/verify_project.py) | Checks execution order, syllabus coverage, evidence and exported plots |
