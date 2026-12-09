# Changelog

This file lists the changes we made in response to feedback from the TAs and peer reviewers.

## TA feedback

| Feedback | Source | What we changed | Evidence |
|---|---|---|---|
| `pyproject.toml` description still says "Add your description here", and the authors list has only one team member | TA, Milestone 1 | <to fill> | <PR link> |
| Table 2 is raw pandas output with extra rows (fit_time, score_time) and code-style labels | TA, Milestone 1 | <to fill> | <PR link> |
| Test accuracy (90.2%) is much higher than CV accuracy (83.1%), but this isn't discussed; small test set (61 patients) | TA, Milestone 1 | <to fill> | <PR link> |
| Missing references for Python, pandas, Altair and Quarto, and no source for the claim that angiography is expensive and invasive | TA, Milestone 1 | <to fill> | <PR link> |
| Small spelling and grammar errors (lines 21 and 210, typos in code comments) and "ST" not explained | TA, Milestone 1 | <to fill> | <PR link> |

## Peer review feedback

| Feedback | Source | What we changed | Evidence |
|---|---|---|---|
| LR vs SVC difference is within one CV standard deviation, and both models use default hyperparameters | Peer review, @sebas-tenro | <to fill> | <PR link> |
| Numbers in the report text are hard-coded instead of read from results files | Peer review, @sebas-tenro | <to fill> | <PR link> |
| EDA figures show proportions without sample sizes, and thal has no panel | Peer review, @sebas-tenro | <to fill> | <PR link> |
| Report shows accuracy and recall but no confusion matrix of the model's errors | Peer review, @catrionamcintosh | <to fill> | <PR link> |
| Categorical codes (e.g. chest pain type 1–4) are not explained | Peer review, @catrionamcintosh | <to fill> | <PR link> |
| Scripts don't follow black style (`black --check` reports all 4 would be reformatted) | Peer review, @catrionamcintosh | <to fill> | <PR link> |
| Correlation checks (Check 10) use num (codes 0–4) instead of the binary target, so a leaking predictor could be missed | Peer review, @datasci201195 | <to fill> | <PR link> |
| The report mentions interpretability of logistic regression but doesn't show how predictors relate to predictions | Peer review, @datasci201195 | <to fill> | <PR link> |
| CONTRIBUTING.md doesn't say where to ask questions or get help | Peer review, @datasci201195 | <to fill> | <PR link> |
| Report lists the authors but not their affiliation | Peer review, @datasci201195 | <to fill> | <PR link> |