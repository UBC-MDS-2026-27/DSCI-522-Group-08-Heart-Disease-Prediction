import pytest
import pandas as pd
from src.create_confusion_matrix import create_confusion_matrix



def test_perfect_predictions():
    y_true = [0, 1]
    y_pred = [0, 1]

    result = create_confusion_matrix(y_true, y_pred)
    assert result.values.tolist() == [[1, 0], [0, 1]]


def test_mixed_predictions():
    y_true = [0, 0, 1, 1]
    y_pred = [0, 1, 0, 1]

    result = create_confusion_matrix(y_true, y_pred)
    assert result.values.tolist() == [[1, 1], [1, 1]]

def test_single_class():
    y_true = [0, 0]
    y_pred = [0, 0]

    result = create_confusion_matrix(y_true, y_pred)
    assert result.values.tolist() == [[2, 0], [0, 0]]

def test_different_lengths():
    y_true = [0, 1]
    y_pred = [0]

    with pytest.raises(ValueError):
        create_confusion_matrix(y_true, y_pred)