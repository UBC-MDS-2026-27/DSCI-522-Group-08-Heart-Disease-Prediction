import os
import sys

import altair as alt
import pandas as pd
import pytest

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.proportion_plot import proportion_plot

# small made-up data to test with
data = pd.DataFrame(
    {
        "sex": [0, 1, 1, 0, 1],
        "age": [45, 60, 52, 38, 70],
        "target": [0, 1, 1, 0, 1],
    }
)


# helper: get the settings of the bar layer and the count-label layer
def get_layers(chart):
    bars, counts = chart.to_dict()["layer"]
    return bars, counts


# normal case 1: a categorical column gives one bar per value (no bins)
def test_categorical_column():
    chart = proportion_plot(data, "sex", "N", "Sex", "By Sex")
    bars, counts = get_layers(chart)
    assert isinstance(chart, alt.LayerChart)
    assert bars["encoding"]["x"]["field"] == "sex"
    assert bars["encoding"]["x"]["type"] == "nominal"
    assert not bars["encoding"]["x"].get("bin")
    assert chart.to_dict()["title"] == "By Sex"


# normal case 2: a numeric column gets grouped into bins
def test_numeric_column_is_binned():
    chart = proportion_plot(data, "age", "Q", "Age (years)", "By Age")
    bars, counts = get_layers(chart)
    assert bars["encoding"]["x"]["field"] == "age"
    assert bars["encoding"]["x"]["bin"] is True
    assert bars["encoding"]["x"]["title"] == "Age (years)"
    assert bars["encoding"]["y"]["aggregate"] == "mean"
    assert bars["encoding"]["y"]["field"] == "target"


# normal case 3: each bar has a label with the number of patients
def test_bars_show_patient_counts():
    chart = proportion_plot(data, "sex", "N", "Sex", "By Sex")
    bars, counts = get_layers(chart)
    assert bars["mark"]["type"] == "bar"
    assert counts["mark"]["type"] == "text"
    assert counts["encoding"]["text"]["aggregate"] == "count"


# edge case: a column where every patient has the same value still works
def test_single_value_column():
    one_value = pd.DataFrame({"sex": [1, 1, 1], "target": [0, 1, 1]})
    chart = proportion_plot(one_value, "sex", "N", "Sex", "By Sex")
    assert isinstance(chart, alt.LayerChart)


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
