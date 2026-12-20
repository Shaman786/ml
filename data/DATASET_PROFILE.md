# CS405PC dataset profile

**MOD = COMP**

## MAIN · student_performance_prediction.csv · 40,000 rows × 7 columns

Column | dtype | role | missing | blank | literal nan | invalid
--- | --- | --- | --- | --- | --- | ---
Student ID | str | ID excluded | 0 | 0 | 0 | 0
Study Hours per Week | float64 | continuous | 1995 | 1995 | 0 | 941
Attendance Rate | float64 | continuous | 1992 | 1992 | 0 | 4142
Previous Grades | float64 | continuous | 1994 | 1994 | 0 | 481
Participation in Extracurricular Activities | str | binary | 2000 | 0 | 2000 | 0
Parent Education Level | str | ordinal | 2000 | 0 | 2000 | 0
Passed | str | pass target | 2000 | 0 | 2000 | 0

Unique IDs 40,000. Duplicate rows 0. Rows with missing features 9,017 (22.54%). Unexpected category labels 0.

Student ID is complete, contrary to the initial assumption. Numeric gaps are empty fields. The categorical fields use literal nan. Invalid measurements become missing.

Negative hours 941. Attendance below zero 5 and above 100 4137. Grades above 100 481, maximum 200.0.

Pass rate among observed labels 50.03%. Pearson correlations with pass {'Study Hours per Week': -0.00987, 'Attendance Rate': 0.00928, 'Previous Grades': 0.00372}. Categorical chi-square p-values {'Participation in Extracurricular Activities': 0.8006, 'Parent Education Level': 0.4126}. These checks cannot establish independence. Section 6 checks gradient boosting against a dummy on five folds.

Use Yes = 1 and No = 0. Exclude unlabeled rows from supervised work. If COMP is absent, use valid previous grades for regression and their terciles for the three bands. Omit previous grades from both feature sets. Never use Student ID.

## COMP · student-mat.csv · 395 rows × 33 columns

Column | dtype | role | missing | outside numeric range
--- | --- | --- | --- | ---
school | str | feature | 0 | nan
sex | str | feature | 0 | nan
age | int64 | feature | 0 | 0
address | str | feature | 0 | nan
famsize | str | feature | 0 | nan
Pstatus | str | feature | 0 | nan
Medu | int64 | feature | 0 | 0
Fedu | int64 | feature | 0 | 0
Mjob | str | feature | 0 | nan
Fjob | str | feature | 0 | nan
reason | str | feature | 0 | nan
guardian | str | feature | 0 | nan
traveltime | int64 | feature | 0 | 0
studytime | int64 | feature | 0 | 0
failures | int64 | feature | 0 | 0
schoolsup | str | feature | 0 | nan
famsup | str | feature | 0 | nan
paid | str | feature | 0 | nan
activities | str | feature | 0 | nan
nursery | str | feature | 0 | nan
higher | str | feature | 0 | nan
internet | str | feature | 0 | nan
romantic | str | feature | 0 | nan
famrel | int64 | feature | 0 | 0
freetime | int64 | feature | 0 | 0
goout | int64 | feature | 0 | 0
Dalc | int64 | feature | 0 | 0
Walc | int64 | feature | 0 | 0
health | int64 | feature | 0 | 0
absences | int64 | feature | 0 | 0
G1 | int64 | earlier grade | 0 | 0
G2 | int64 | earlier grade | 0 | 0
G3 | int64 | target only | 0 | 0

Duplicate rows 0. Numeric ranges follow the UCI codebook. A dash denotes a categorical field. Passes 265. G3 on a 0–20 scale is the regression target. Pass means G3 ≥ 10. Low is below 10, medium is 10–14 and high is 15–20. G3 and derived labels never enter X.

P. Cortez (2008), [Student Performance](https://doi.org/10.24432/C5TG7T), UCI Machine Learning Repository. Unmodified math CSV under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
