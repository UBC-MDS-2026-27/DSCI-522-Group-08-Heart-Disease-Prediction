# Changelog

This file lists the changes we made in response to feedback from the TAs and peer reviewers.

## TA feedback

| Feedback | Source | What we changed | Evidence |
|---|---|---|---|
| `pyproject.toml` description still says "Add your description here", and the authors list has only one team member | TA, Milestone 1 | Added UBC MDS affiliations for all authors in the report and a "Getting Help" section in CONTRIBUTING.md. Replaced the placeholder description in pyproject.toml with a real project description and added all four team members to the authors list. | ([#87](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/87)) |
| Table 2 is raw pandas output with extra rows (fit_time, score_time) and code-style labels | TA, Milestone 1 | Table 2 cleaned up with only accuracy and recall with readable labels | ([#88](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/88)) |
| Test accuracy (90.2%) is much higher than CV accuracy (83.1%), but this isn't discussed; small test set (61 patients) | TA, Milestone 1 | Added a discussion of the gap between test and CV accuracy in the Discussion, noting that the small test set (61 patients) means the test score should be read with caution. | ([#89](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/89)) |
| Missing references for Python, pandas, Altair and Quarto, and no source for the claim that angiography is expensive and invasive | TA, Milestone 1 | Added references with DOIs for Python, pandas, pandera, Altair and Quarto, cited in a new "Software" section in Methods. | ([#90](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/90)) |
| Small spelling and grammar errors (lines 21 and 210, typos in code comments) and "ST" not explained | TA, Milestone 1 | Fixed typos, grammar and added description for ST under EDA section | ([#91](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/91)) |

## Peer review feedback

| Feedback | Source | What we changed | Evidence |
|---|---|---|---|
| LR vs SVC difference is within one CV standard deviation, and both models use default hyperparameters | Peer review, @sebas-tenro | Discussed model comparison uncertainty and hyperparameter tuning | ([#92](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/92)) |
| Numbers in the report text are hard-coded instead of read from results files | Peer review, @sebas-tenro | All numbers in the report text are now read from the results files with inline code instead of being typed by hand. | ([#93](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/93)) |
| EDA figures show proportions without sample sizes, and thal has no panel | Peer review, @sebas-tenro | Showed patient counts on EDA charts and added a thal panel | ([#94](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/94)) |
| Report shows accuracy and recall but no confusion matrix of the model's errors | Peer review, @catrionamcintosh | Added a confusion matrix to the Results section, explained the false negatives and false positives. | ([#95](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/95)) |
| Categorical codes (e.g. chest pain type 1–4) are not explained | Peer review, @catrionamcintosh | Added a table explaining each variable and its codes  | ([#96](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/96)) |
| Scripts don't follow black style (`black --check` reports all 4 would be reformatted) | Peer review, @catrionamcintosh | Format code with black and pin dev dependencies. | ([#97](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/97)) |
| Correlation checks (Check 10) use num (codes 0–4) instead of the binary target, so a leaking predictor could be missed | Peer review, @datasci201195 | Created the binary target before the correlation checks. Updated Check 10 to use the binary target and exclude num, and updated Check 11 to exclude both num and target. Successfully tested all validation checks using Docker. | ([#99](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/99)) |
| The report mentions interpretability of logistic regression but doesn't show how predictors relate to predictions | Peer review, @datasci201195 | Added and explained a small table which shows the 10 largest coefficients, explains how to read them (scaled numeric features, yes/no features, one-hot categories), and compares examples with the EDA  | ([#100](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/100)) |
| CONTRIBUTING.md doesn't say where to ask questions or get help, Report lists the authors but not their affiliation | Peer review, @datasci201195 | Added UBC MDS affiliations for all authors in the report and a "Getting Help" section in CONTRIBUTING.md. | ([#101](https://github.com/UBC-MDS-2026-27/DSCI-522-Group-08-Heart-Disease-Prediction/issues/101)) |
