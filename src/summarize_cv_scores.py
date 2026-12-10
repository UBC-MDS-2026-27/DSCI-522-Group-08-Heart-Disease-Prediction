# summarize_cv_scores.py
# Runs cross-validation for one model and summarises the scores.

import pandas as pd
from sklearn.model_selection import cross_validate


def summarize_cv_scores(model, X, y, scoring, cv=5):
    """
    Run k-fold cross-validation on a model and summarise the scores.

    Parameters
    ----------
    model : sklearn estimator or Pipeline
        The model to evaluate.
    X : pandas.DataFrame
        The features of the training data.
    y : pandas.Series or array-like
        The target of the training data.
    scoring : str or list of str
        The scoring metric(s) to compute, e.g. ["accuracy", "recall"].
    cv : int, default 5
        The number of cross-validation folds. Must be at least 2.

    Returns
    -------
    pandas.DataFrame
        One row per score (fit time, score time, and the train and
        validation score of each metric) and two columns: the mean and
        the standard deviation across folds, rounded to 3 decimals.

    Raises
    ------
    TypeError
        If X is not a pandas DataFrame.
    ValueError
        If cv is not an integer of at least 2.

    Examples
    --------
    >>> summarize_cv_scores(model, X_train, y_train, ["accuracy", "recall"])
    """
    if not isinstance(X, pd.DataFrame):
        raise TypeError("X must be a pandas DataFrame.")
    if not isinstance(cv, int) or cv < 2:
        raise ValueError("cv must be an integer of at least 2.")

    scores = cross_validate(
        model, X, y, scoring=scoring, cv=cv, return_train_score=True
    )
    return pd.DataFrame(scores).agg(["mean", "std"]).round(3).T
