# CS405PC · Can we predict who will pass mathematics?

**[Start here · Instructor guide and file locations](docs/START_HERE.md)**

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/01_ml_basics.ipynb)
[Beginner notebook](notebooks/01_ml_basics.ipynb) · [Class guide](docs/BEGINNER_GUIDE.md) · [Full Units I and II notebook](notebooks/student_performance_ml.ipynb) · [Syllabus coverage](docs/COVERAGE.md) · [Download the full project](https://github.com/Shaman786/ml/archive/refs/heads/main.zip)

**New to Python? Start with the six beginner classes.** Learn how to read one row of a table, clean errors, choose clues, train a model, check its mistakes and test a hypothesis. Each lesson has a small exercise. [See all 44 Unit I and II topics by class](docs/BEGINNER_COVERAGE.md), including guided demonstrations for the harder topics. The Colab badge and the Python launcher both open this version.

The [full reference lab](docs/PROJECT_OVERVIEW.md) covers 44 syllabus topics in 12 sections. Open it with `python run.py --reference` (use `python3` on macOS or Linux), or [open the reference in Colab](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/student_performance_ml.ipynb).

## Three introductory Colab notebooks

Start here for Python practice. Each notebook runs independently and includes exercises with worked answers. The first two use small examples. The third loads the practice CSV automatically.

1. [DataFrame operations for cleaning](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/foundations/01_dataframe_operations.ipynb)
2. [NumPy arrays for machine learning](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/foundations/02_numpy_for_ml.ipynb)
3. [Data cleaning with 40,000 practice records](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/foundations/03_data_cleaning.ipynb)

## Choose how to open the lab

- **Google Colab** — Click the badge above, connect to a standard CPU runtime and choose **Runtime → Run all**. The beginner notebook uses the standard Colab libraries and reads each CSV from this repository when needed. No Drive mount or GitHub token is needed. Save a copy to Drive to keep your edits.
- **Jupyter Notebook** — Extract the ZIP and follow the [Python setup](#local-setup). Keep the data folder alongside the notebooks folder.
- **Offline reading** — Download the [HTML report](https://raw.githubusercontent.com/Shaman786/ml/main/reports/student_performance_ml.html) and open it in a browser. If the browser displays the source, save the link as an HTML file. The report includes expandable code and the figures.

## Local setup

**Start with Python only.** Use a current 64-bit [Python](https://www.python.org/downloads/) 3.12, 3.13 or 3.14 installation with the standard `venv` and `pip` tools. Python 3.14.1 is excluded by NetworkX, and the pinned pgmpy release does not support Python 3.15. Git, uv and a separate Jupyter installation are optional.

1. [Download the project ZIP](https://github.com/Shaman786/ml/archive/refs/heads/main.zip) and extract it.
2. Open a terminal in the extracted folder containing `run.py` and `requirements.txt`.
3. Run the command for your computer.

| Computer | Start the notebook |
|---|---|
| Windows PowerShell or Command Prompt | `py run.py` or `python run.py` |
| macOS or Linux | `python3 run.py` |

The [launcher](run.py) creates a local `.venv`, installs [requirements.txt](requirements.txt) with pip and opens the notebook in your browser. The first run needs internet access and may take several minutes. Press **Shift + Enter** to run one cell at a time. Stop the server with **Ctrl+C** in the terminal. Use the same start command next time to reuse the environment.

If you have multiple Python versions, select one explicitly with `py -3.14 run.py` on Windows or `python3.14 run.py` on macOS and Linux. If your Linux distribution omits `venv`, install its matching Python venv package first.

### Install without opening a browser

Run `py run.py --setup-only` on Windows or `python3 run.py --setup-only` on macOS and Linux. This also checks the installed dependencies. In an editor such as VS Code, select the Python interpreter inside `.venv` as the notebook kernel.

### Manual setup with venv and pip

These commands are an alternative to the launcher. They use the environment's Python directly, so shell activation and PowerShell execution policy changes are unnecessary.

**Windows**

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m notebook notebooks/01_ml_basics.ipynb
```

If your Windows installation uses `python` instead of `py`, use `python -m venv .venv` for the first command.

**macOS or Linux**

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m notebook notebooks/01_ml_basics.ipynb
```

### Rebuild and check the results

To execute both notebooks from top to bottom, regenerate the HTML and check all 44 topics, run `py run.py --rebuild` on Windows or `python3 run.py --rebuild` on macOS and Linux. This overwrites the saved notebook outputs, dataset profile, figures and HTML report. Save any unsaved notebook edits first.

The two CSVs are included for offline use after installation. The verifier checks the syllabus IDs, execution sequence, evidence and embedded figures. If you change the datasets, review the interpretations and audit again.

## Beginner result

The beginner model uses four inputs and one test set. It predicts 69 of 79 outcomes correctly (87.3%). The majority baseline gets 53 right (67.1%). The extra five-fold comparisons in Classes 4–6 use only training rows. Their scores are practice results. The reference lab below also uses a different feature set.

## Reference lab findings

Earlier grades account for much of the predictive performance on the 395-student mathematics cohort. On identical stratified five-fold splits, logistic regression averaged **92.66% with G1 and G2** and **69.11% after removing both**. Always predicting a pass scored **67.09%**. The difference of 23.5 percentage points describes this cohort.

| Question | Experiment | Mean accuracy |
|---|---|---:|
| How well does an untuned tree do? | v1, five outer folds | 86.08% |
| Can feature construction, selection and tuning improve on v1? | v2, three inner folds within each of five outer folds | 92.41% |
| How does a probability model compare? | Constructed features, PCA and Gaussian Naive Bayes | 83.29% |
| Do the original study habits support prediction? | MAIN, gradient boosting vs majority baseline | 50.07% vs 50.03% |

The simpler fixed logistic model slightly outscored tuned v2. That small difference does not establish a dependable advantage. The original cohort shows little evidence of useful prediction.

## Reference lab route

| Unit | Sections | Questions to investigate |
|---|---|---|
| I | 1–3 | What counts as an error in a support decision? Which values should be cleaned, and why should missing labels be excluded? |
| I | 4–6 | How does an always-pass classifier miss every failing student? Why can near-perfect training accuracy coexist with chance performance? |
| II | 7–9 | Which information do PCA and LDA retain? What changes when both earlier grades are removed? |
| II | 10–12 | How do conditional probabilities change with the denominator? Why does smoothing help? What does the proposed network assume? |

The [coverage audit](docs/COVERAGE.md) maps all 44 topics to cell positions and visible results. [The profile](data/DATASET_PROFILE.md) documents both cohorts. The [project plan](docs/PLAN.md) describes the sequence.

## Project layout

| Path | Contents |
|---|---|
| [notebooks/](notebooks/) | Beginner lessons and the full reference lab for Jupyter and Colab |
| [data/](data/) | Two CSVs and the generated dataset profile |
| [docs/](docs/) | Five- and six-class schedules, project plan and coverage audit |
| [reports/](reports/) | Portable HTML reading copy |
| [outputs/figures/](outputs/figures/) | 26 classroom figures as PNG files |
| [scripts/](scripts/) | HTML exporter and project verifier |
| [run.py](run.py), [requirements.txt](requirements.txt) | Python launcher and pinned packages for pip |
| [pyproject.toml](pyproject.toml), [uv.lock](uv.lock) | Project metadata and optional uv environment |

## Data and assumptions

- **MAIN** is the supplied [40,000-row file](data/student_performance_prediction.csv). Its provenance is undocumented. Student ID is complete, numeric gaps are empty fields and categorical gaps use the literal text nan. No identifier is a predictor. Missing pass labels are excluded from supervised work and retained for the self-training exercise.
- **COMP** is Paulo Cortez (2008), [Student Performance](https://doi.org/10.24432/C5TG7T), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [mathematics CSV](data/student-mat.csv) was extracted unchanged from the [official archive](https://archive.ics.uci.edu/static/public/320/student+performance.zip). Its source schema has 33 columns. The cohorts are analyzed separately.
- **MOD = COMP** for §§4–6, 8–9 and 11–12. The final grade G3 defines a pass at 10 or higher, low below 10, medium from 10 to 14, and high at 15 or above. Regression predicts G3 directly. All 32 original predictors are available for the main comparison. The small Bayes examples use selected fields for readable calculations.
- If COMP is absent, the notebook falls back to MAIN and excludes previous grades when predicting their terciles or continuous values. The supplied audit and results apply to the included COMP run only.
- G1 and G2 become available after the first and second grading periods. A model using them cannot support an enrolment-time forecast. The reduced model still contains fields such as absences whose timing is uncertain. Check data availability, fairness and independent validation before considering any use with students.
- Estimator seeds and splits use 42 where applicable. Training-only imputation, encoding, scaling and selection are fitted inside evaluated pipelines. Several sections reuse a holdout for teaching. Section 12 scores the tuning procedure with nested cross-validation. The 200-resample bias–variance illustration uses a finite empirical population. The graph expresses assumptions and cannot establish causation.
