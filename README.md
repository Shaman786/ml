# CS405PC · Can we predict who will pass mathematics?

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Shaman786/ml/blob/main/notebooks/student_performance_ml.ipynb)
[View the executed notebook](notebooks/student_performance_ml.ipynb) · [Teaching guide](docs/PROJECT_OVERVIEW.md) · [Syllabus coverage](docs/COVERAGE.md) · [Download the full project](https://github.com/Shaman786/ml/archive/refs/heads/main.zip)

A practical lab for Units I and II of the R25 B.Tech. CSE (Data Science) Machine Learning syllabus. Explore two student cohorts through 12 sections, 44 syllabus topics and 26 figures.

## Choose how to open the lab

- **Google Colab** — Click the badge above, connect to a standard CPU runtime and choose **Runtime → Run all**. The first code cell installs the extras and fetches both CSVs from this repository. No Drive mount or GitHub token is needed. Save a copy to Drive to keep your edits.
- **Jupyter Notebook** — Clone the repository or extract the complete ZIP. Follow the [local setup](#local-setup) below. Keep the data folder alongside the notebooks folder.
- **Offline reading** — Download the [HTML report](https://raw.githubusercontent.com/Shaman786/ml/main/reports/student_performance_ml.html) and open it in a browser. If the browser displays the source, save the link as an HTML file. The report includes expandable code and the figures.

## Main finding

Earlier grades account for much of the predictive performance on the 395-student mathematics cohort. On identical stratified five-fold splits, logistic regression averaged **92.66% with G1 and G2** and **69.11% after removing both**. Always predicting a pass scored **67.09%**. The difference of 23.5 percentage points describes this cohort.

| Question | Experiment | Mean accuracy |
|---|---|---:|
| How well does an untuned tree do? | v1, five outer folds | 86.08% |
| Can feature construction, selection and tuning improve on v1? | v2, three inner folds within each of five outer folds | 92.41% |
| How does a probability model compare? | Constructed features, PCA and Gaussian Naive Bayes | 83.29% |
| Do the original study habits support prediction? | MAIN, gradient boosting vs majority baseline | 50.07% vs 50.03% |

The simpler fixed logistic model slightly outscored tuned v2. That small difference does not establish a dependable advantage. The original cohort shows little evidence of useful prediction.

## Classroom route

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
| [notebooks/](notebooks/) | The executed teaching notebook used in Jupyter and Colab |
| [data/](data/) | Two CSVs and the generated dataset profile |
| [docs/](docs/) | Five- and six-class schedules, project plan and coverage audit |
| [reports/](reports/) | Portable HTML reading copy |
| [outputs/figures/](outputs/figures/) | 26 classroom figures as PNG files |
| [scripts/](scripts/) | HTML exporter and project verifier |
| [pyproject.toml](pyproject.toml), [uv.lock](uv.lock), [requirements.txt](requirements.txt) | Local Python environment and pinned dependencies |

## Local setup

With Git and uv installed, run the following. If you already extracted the ZIP, open a terminal in its top-level directory and start at `uv sync`.

```sh
git clone https://github.com/Shaman786/ml.git
cd ml
uv sync --locked
uv run --locked jupyter notebook notebooks/student_performance_ml.ipynb
```

Choose **Run → Run All Cells**. For JupyterLab, use `uv run --locked jupyter lab` and open the notebook in `notebooks/`. The notebook finds the CSVs whether the working directory is the project root or `notebooks/`.

For pip on Linux or macOS, use Python 3.14 and run the following from the project root.

```sh
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
jupyter notebook notebooks/student_performance_ml.ipynb
```

The local lockfile targets Python 3.14. Colab uses its own runtime and the notebook setup cell. The full local environment includes Jupyter and the export tools.

## Rebuild and check the results

Run these commands from the project root. With an activated pip environment, omit `uv run --locked`.

```sh
uv run --locked jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=180 notebooks/student_performance_ml.ipynb
uv run --locked python scripts/export_html.py
uv run --locked python scripts/verify_project.py
```

A local run takes about 75 seconds on the test machine. Both CSVs are included for offline use after installing dependencies. The notebook regenerates the profile and figures. The exporter embeds the outputs, adds navigation and figure descriptions, and removes external scripts.

The verifier checks the exact ID set, section order, execution sequence, coverage references, visible output markers and embedded figures. It verifies the supplied two-cohort run. If you change datasets, review both the interpretations and the audit again.

## Data and assumptions

- **MAIN** is the supplied [40,000-row file](data/student_performance_prediction.csv). Its provenance is undocumented. Student ID is complete, numeric gaps are empty fields and categorical gaps use the literal text nan. No identifier is a predictor. Missing pass labels are excluded from supervised work and retained for the self-training exercise.
- **COMP** is Paulo Cortez (2008), [Student Performance](https://doi.org/10.24432/C5TG7T), UCI Machine Learning Repository, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [mathematics CSV](data/student-mat.csv) was extracted unchanged from the [official archive](https://archive.ics.uci.edu/static/public/320/student+performance.zip). Its source schema has 33 columns. The cohorts are analyzed separately.
- **MOD = COMP** for §§4–6, 8–9 and 11–12. The final grade G3 defines a pass at 10 or higher, low below 10, medium from 10 to 14, and high at 15 or above. Regression predicts G3 directly. All 32 original predictors are available for the main comparison. The small Bayes examples use selected fields for readable calculations.
- If COMP is absent, the notebook falls back to MAIN and excludes previous grades when predicting their terciles or continuous values. The supplied audit and results apply to the included COMP run only.
- G1 and G2 become available after the first and second grading periods. A model using them cannot support an enrolment-time forecast. The reduced model still contains fields such as absences whose timing is uncertain. Check data availability, fairness and independent validation before considering any use with students.
- Estimator seeds and splits use 42 where applicable. Training-only imputation, encoding, scaling and selection are fitted inside evaluated pipelines. Several sections reuse a holdout for teaching. Section 12 scores the tuning procedure with nested cross-validation. The 200-resample bias–variance illustration uses a finite empirical population. The graph expresses assumptions and cannot establish causation.
