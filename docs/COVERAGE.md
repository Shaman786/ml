# CS405PC · Units I and II

## Summary

**44 Covered · 0 Partial · 0 Missed** across the supplied 44 topics. MOD = COMP, the 395-row mathematics cohort. MAIN supplies the data quality exercises, probability examples and negative control.

References use the zero-based notebook position, counting every Markdown and code cell. Each row points to an executed output. The final column is the literal output marker used by the verifier. Explanations, related plots and calculations can span adjacent cells.

| ID | Topic | Status | Meaningful on this data? | Section / cell | Evidence | Notes | Output marker |
|---|---|---|---|---|---|---|---|
| U1.1 | Types of human learning | Covered | Yes | §1 / 10 | Worked examples, feedback, discovery and guided practice map to learning approaches. | The Markdown table adds trial and error. | How a student learns |
| U1.2 | Machine learning process | Covered | Yes | §1 / 10 | The workflow moves from framing to evaluation and comparison. | The sections follow these stages. | Frame the decision |
| U1.3 | Well-posed learning problem | Covered | Yes | §1 / 10 | The task, experience and performance table specifies 38,000 labeled examples and held-out metrics. | Two thousand outcomes are missing. | Experience |
| U1.4 | Types of ML and comparison | Covered | Yes | §1 / 15 | The comparison shows accuracy, silhouette and training label counts. | Reinforcement learning is conceptual. | Semi-Supervised |
| U1.5 | Applications of ML | Covered | Yes | §1 / 10 | The tutor example identifies a failing student predicted to pass. | A wrong pass prediction can prevent an offer of support. | missed support case |
| U1.6 | ML activities | Covered | Yes | §1 / 10 | The activities table links each practical step to its section. | Includes evaluation and iteration. | ML activities |
| U1.7 | Types of data | Covered | Yes | §2 / 18 | The data dictionary gives types, domains and reasons for all seven fields. | Student ID is excluded. | Identifier |
| U1.8 | Dataset understanding | Covered | Yes | §2 / 19 | Schema, counts, numeric summaries and categorical frequencies describe MAIN. | See also the generated data profile. | Data columns |
| U1.9 | Plotting and exploration | Covered | Yes | §2 / 22 | Category counts and a heatmap show balance and weak linear associations. | Cells 20–21 add missingness and numeric plots. | image/png |
| U1.10 | Checking data quality | Covered | Yes | §3 / 25 | Row and column checks, outliers, validity tests and duplicates reveal 9,017 incomplete feature rows. | Missingness tests use observed labels. | 22.54% |
| U1.11 | Remediation | Covered | Yes | §3 / 26 | Masked-value errors compare four imputers. Median MAE is about 10.09, versus 10.84 for kNN. | Cell 27 caps the training data for illustration. | KNN (k=5) |
| U1.12 | Data pre-processing | Covered | Yes | §3 / 28 | Training-only encoding and scaling summaries accompany identical majority scores before and after cleaning. | The dummy ignores its inputs. | Standard_Mean |
| U1.13 | Selecting a model | Covered | Yes | §4 / 32 | The candidate table gives use cases and fit strategies. | Cell 46 compares their performance under cross-validation. | Purpose |
| U1.14 | Predictive and descriptive models | Covered | Yes | §4 / 35 | The inertia curve compares seven KMeans solutions alongside trained predictive models. | The elbow is weak. Distinct groups are unsupported. | image/png |
| U1.15 | Supervised model training | Covered | Yes | §4 / 34 | Four classifiers and two regressors each train on 316 students. | The regression split is independent of the pass split. | Trained 4 classifiers |
| U1.16 | Cross-validation | Covered | Yes | §6 / 46 | Five stratified folds compare logistic accuracy of 0.9266 against the 0.6709 dummy. | Fold variation is descriptive. | CV_Acc_Std |
| U1.17 | Bootstrapping | Covered | Yes | §6 / 48 | Two hundred bootstrap resamples give percentile intervals for accuracy. | Conditional on the fitted models and held-out sample. | Bootstrap_95CI_Low |
| U1.18 | Lazy vs eager learner | Covered | Yes | §4 / 36 | Five repetitions separate fit and prediction times for a tree and kNN. | Runtime varies across machines. | Predict_ms_mean |
| U1.19 | Underfitting and overfitting | Covered | Yes | §6 / 51 | The deep tree gets 0.9989 training and 0.5101 test accuracy on MAIN. | Cell 45 contrasts an underfitting constant predictor with higher-capacity COMP models. | 0.9989 |
| U1.20 | Bias-variance trade-off | Covered | Yes | §6 / 49 | A deeper tree reduces squared bias while variance initially rises. Each row verifies the noise term. | The reference population is empirical and uses G2 alone. | Brier error |
| U1.21 | Performance parameters: classification | Covered | Yes | §5 / 39 | Confusion matrices, reports and ROC curves show why always predicting pass misses all 26 failures. | Positive class means pass. | ROC-AUC |
| U1.22 | Performance parameters: regression | Covered | Yes | §5 / 40 | Linear regression reduces grade RMSE from 4.5502 to 2.3784, with residual plots. | R² is 0.7241 on the holdout. | RMSE |
| U1.23 | Performance parameters: clustering | Covered | Yes | §5 / 41 | Silhouette, inertia, Davies–Bouldin and adjusted Rand scores compare k from 2 to 6. | The maximum silhouette is about 0.11. This demonstrates weak separation. | Davies_Bouldin |
| U1.24 | Improving performance of a model | Covered | Yes | §6 / 50 | The tuned tree improved test accuracy from 0.8481 to 0.8861. Scaling kNN hurt on this split. | Cell 97 adds nested validation. | Tuned tree |
| U2.1 | Feature transformation | Covered | Yes | §7 / 54 | Skewness and plots compare raw grades, log, power transformation, bins and scaling. | Invalid raw grades illustrate a heavy tail only. | Yeo-Johnson |
| U2.2 | Feature construction | Covered | Yes | §7 / 55 | Interactions, a ratio and an attendance flag change MAIN CV performance only slightly. | Cell 95 builds trend, prior mean and log absences on COMP. | AFTER  feature construction |
| U2.3 | Feature extraction by PCA | Covered | Yes | §8 / 58 | The scree plot reaches 90% variance with 21 of 41 components. | The two-dimensional projection is for comparison. | Components for 90% |
| U2.4 | Feature extraction by SVD | Covered | Yes | §8 / 59 | The component and eigenvalue checks agree numerically. Rank reconstruction errors decrease. | Signs align per vector. | sign alignment |
| U2.5 | Feature extraction by LDA | Covered | Yes | §8 / 61 | Two LDA coordinates give 0.8354 accuracy versus 0.6329 with two PCA coordinates and 0.4810 for the dummy. | Both projections use the same test students. | LDA (2D) |
| U2.6 | Feature relevancy measures | Covered | Yes | §9 / 64 | Variance screening, contingency tests, ANOVA and mutual information highlight G2 and G1. | Sparse chi-square cells are flagged. Rankings are exploratory. | Mutual_Info |
| U2.7 | Feature redundancy measures | Covered | Yes | §9 / 65 | G1 and G2 exceed the 0.8 correlation threshold. | Cell 66 balances normalized relevance and redundancy. | 0.848 |
| U2.8 | Feature selection process | Covered | Yes | §9 / 69 | The training CV search selects three predictors. The test accuracy is 0.8861 versus 0.6709. | The held-out split does not select k. | Smallest k |
| U2.9 | Feature selection approaches (filter, wrapper, embedded) | Covered | Yes | §9 / 68 | The comparison shows filtering, RFE, forward search, L1 and tree rankings. | Cell 70 removes both earlier grades on identical folds. | Forward SFS |
| U2.10 | Joint probability | Covered | Yes | §10 / 73 | Two normalized joint tables include marginal totals. | Both use the same complete cases. | Joint P(Parent Education |
| U2.11 | Conditional probability | Covered | Yes | §10 / 73 | Both conditioning directions are printed and the product rule is checked. | Read percentages with their respective denominators. | Conditional P(Parent Education |
| U2.12 | Bayes rule | Covered | Yes | §10 / 73 | Bayes and direct counting give the same conditional probability. | The two independence tests do not establish independence. | 0.500613 |
| U2.13 | Common discrete distributions | Covered | Yes | §10 / 74 | Bernoulli frequency, ten-student binomial draws and two fits for missing counts are visible. | The simulations illustrate probabilities only. | Binomial_PMF |
| U2.14 | Common continuous distributions | Covered | Yes | §10 / 75 | Density overlays, Q–Q plots and tests show why raw grades fit a normal poorly. | Hours and attendance use corrected values. | Normaltest_stat |
| U2.15 | Dealing with multiple random variables | Covered | Yes | §10 / 76 | Covariance, correlations, conditional summaries and a pair plot show joint variation. | The plot uses 2,000 complete observations. | Covariance matrix |
| U2.16 | Central limit theorem | Covered | Yes | §10 / 77 | At sample sizes 5, 30 and 100, standard errors shrink as predicted. | Each panel uses 2,000 resampled means. | Empirical_SE |
| U2.17 | Bayes classifier | Covered | Yes | §11 / 82 | G1 and G2 joint counts yield class posteriors and 0.8608 accuracy. | No conditional independence assumption for the pair. | Full joint-count |
| U2.18 | Multi-class classification | Covered | Yes | §11 / 86 | Three grade bands are evaluated by class, macro and weighted metrics with confusion matrices. | Cell 87 verifies an individual posterior. | weighted avg |
| U2.19 | Naive Bayes classifier | Covered | Yes | §11 / 85 | Scratch probabilities agree with sklearn to floating-point precision, alongside a Gaussian comparison. | In cell 84 smoothing removes the zero probabilities for 57 of 79 cases. | Max prob diff |
| U2.20 | Bayesian belief network | Covered | Yes | §12 / 91 | Two conditional queries, a proposed DAG and BIC search show dependencies. | Cell 90 shows all five CPTs. Cell 92 compares both models on identical inputs. | HillClimbSearch |

## Missed or Partial

None in this two-cohort run. A successful demonstration of clustering metrics can show that the clusters overlap. It does not require discovery of natural groups. Similarly, the MAIN construction experiment measures a weak result. The COMP pipeline also constructs and evaluates features on a cohort with predictive information.

## Deliberate simplifications

- Regression, trees, kNN and KMeans are used as tools. Their internals belong to later units. Reinforcement learning appears only as a conceptual comparison.
- The imputer benchmark uses 3,000 complete numeric rows. The MAIN silhouette uses 4,000 sampled rows. The bootstrap treats the training distribution of G2 and pass status as a finite reference population.
- Forward selection searches numeric columns. The joint classifier uses two binned marks. The Naive Bayes exercise adds absences. The network uses fixed domain thresholds.
- One holdout supports teaching comparisons. It is reused across exercises. The final tuning comparison uses separate inner and outer folds.

## Things I could not verify

The files do not establish when all covariates became available, how the model would perform at another school, or whether an intervention would help a particular student. The observed differences do not establish causation. This audit describes the two supplied files and does not certify future runs with different inputs.
