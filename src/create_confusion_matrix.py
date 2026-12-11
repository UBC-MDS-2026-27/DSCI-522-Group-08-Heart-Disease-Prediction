import pandas as pd
from sklearn.metrics import confusion_matrix


def create_confusion_matrix(y_true, y_pred):
    """
    Create a labelled confusion matrix for binary classification.

    Parameters
    ----------
    y_true : array-like
        Actual binary labels (0 or 1).
    y_pred : array-like
        Predicted binary labels (0 or 1).

    Returns
    -------
    pandas.DataFrame
        Confusion matrix with actual labels as rows
        and predicted labels as columns.
    """


    cm = confusion_matrix(y_true, y_pred, labels=[0, 1])

    cm_table = pd.DataFrame(
        cm,
        index=["Actual No Disease", "Actual Disease"],
        columns=["Predicted No Disease", "Predicted Disease"],
    )

    return cm_table