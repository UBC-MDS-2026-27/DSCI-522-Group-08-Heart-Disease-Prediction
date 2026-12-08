import os
import sys

import altair as alt
import pandas as pd
import pytest

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.proportion_plot import proportion_plot


# small made-up data to test with
data = pd.DataFrame({
    "sex": [0, 1, 1, 0, 1],
    "age": [45, 60, 52, 38, 70],
    "target": [0, 1, 1, 0, 1],
})


# normal case 1: a categorical column gives one bar per value (no bins)
def test_categorical_column():
    chart = proportion_plot(data, "sex", "N", "Sex", "By Sex")
    x = chart.to_dict()["encoding"]["x"]
    assert isinstance(chart, alt.Chart)
    assert x["field"] == "sex"
    assert x["type"] == "nominal"
    assert not x.get("bin")
    assert chart.to_dict()["title"] == "By Sex"


# normal case 2: a numeric column gets grouped into bins
def test_numeric_column_is_binned():
    chart = proportion_plot(data, "age", "Q", "Age (years)", "By Age")
    x = chart.to_dict()["encoding"]["x"]
    y = chart.to_dict()["encoding"]["y"]
    assert x["field"] == "age"
    assert x["bin"] is True
    assert x["title"] == "Age (years)"
    assert y["aggregate"] == "mean"
    assert y["field"] == "target"


# edge case: a column where every patient has the same value still works
def test_single_value_column():
    one_value = pd.DataFrame({"sex": [1, 1, 1], "target": [0, 1, 1]})
    chart = proportion_plot(one_value, "sex", "N", "Sex", "By Sex")
    assert isinstance(chart, alt.Chart)


# error cases: wrong inputs give a clear error
def test_column_not_in_data():
    with pytest.raises(ValueError):
        proportion_plot(data, "cholesterol", "Q", "Cholesterol", "By Cholesterol")


def test_wrong_column_type():
    with pytest.raises(ValueError):
        proportion_plot(data, "age", "X", "Age", "By Age")


def test_data_not_a_dataframe():
    with pytest.raises(TypeError):
        proportion_plot([1, 2, 3], "age", "Q", "Age", "By Age")