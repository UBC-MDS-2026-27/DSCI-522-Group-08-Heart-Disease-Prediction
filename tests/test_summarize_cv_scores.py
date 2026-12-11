# test_summarize_cv_scores.py
# Tests for src/summarize_cv_scores.py

import pandas as pd
import pytest
from sklearn.dummy import DummyClassifier

from src.summarize_cv_scores import summarize_cv_scores


@pytest.fixture
def toy_data():
    """A small, balanced dataset that is fast to cross-validate."""
    X = pd.DataFrame({"feature": range(20)})
    y = pd.Series([0, 1] * 10)
    return X, y


# Normal case 1: the table has the expected rows and columns
def test_returns_expected_shape(toy_data):
    X, y = toy_data
    result = summarize_cv_scores(DummyClassifier(), X, y, ["accuracy", "recall"])
    assert isinstance(result, pd.DataFrame)
    assert list(result.columns) == ["mean", "std"]
    expected_rows = {
        "fit_time",
        "score_time",
        "test_accuracy",
        "train_accuracy",
        "test_recall",
        "train_recall",
    }
    assert set(result.index) == expected_rows


# Normal case 2: the scores are valid proportions
def test_scores_between_0_and_1(toy_data):
    X, y = toy_data
    result = summarize_cv_scores(DummyClassifier(), X, y, ["accuracy", "recall"])
    scores = result.loc[["test_accuracy", "test_recall"], "mean"]
    assert ((scores >= 0) & (scores <= 1)).all()


# Edge case: the smallest allowed number of folds still works
def test_minimum_folds(toy_data):
    X, y = toy_data
    result = summarize_cv_scores(DummyClassifier(), X, y, ["accuracy"], cv=2)
    assert "test_accuracy" in result.index


# Error case 1: X must be a DataFrame
def test_error_when_X_not_dataframe(toy_data):
    X, y = toy_data
    with pytest.raises(TypeError):
        summarize_cv_scores(DummyClassifier(), X.values, y, ["accuracy"])


# Error case 2: cv must be at least 2
def test_error_when_cv_too_small(toy_data):
    X, y = toy_data
    with pytest.raises(ValueError):
        summarize_cv_scores(DummyClassifier(), X, y, ["accuracy"], cv=1)
