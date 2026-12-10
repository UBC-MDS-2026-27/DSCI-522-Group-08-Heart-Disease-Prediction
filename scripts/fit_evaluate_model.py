# fit_evaluate_model.py
# Compares a dummy classifier, logistic regression and an SVC with 5-fold
# cross-validation on the training data, then fits the best model
# (logistic regression) on the full training set, evaluates it on the
# test set, and saves the score tables and the fitted model.

import os
import pickle
import click
import numpy as np
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, OrdinalEncoder, StandardScaler
from sklearn.svm import SVC

import sys

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.summarize_cv_scores import summarize_cv_scores


@click.command()
@click.option(
    "--train-data",
    type=str,
    required=True,
    help="File path to the training data CSV (e.g. data/processed/heart_train.csv)",
)
@click.option(
    "--test-data",
    type=str,
    required=True,
    help="File path to the test data CSV (e.g. data/processed/heart_test.csv)",
)
@click.option(
    "--results-to",
    type=str,
    required=True,
    help="Folder name to save the score tables in (e.g. results)",
)
@click.option(
    "--model-to",
    type=str,
    required=True,
    help="File path to save the fitted model (e.g. results/logreg_model.pickle)",
)
@click.option(
    "--seed",
    type=int,
    default=123,
    help="Random seed, so results are the same every run",
)
def main(train_data, test_data, results_to, model_to, seed):
    """Fit, compare and evaluate heart disease classification models."""
    os.makedirs(results_to, exist_ok=True)
    os.makedirs(os.path.dirname(model_to) or ".", exist_ok=True)

    # Read the data made by the split script
    train_df = pd.read_csv(train_data)
    test_df = pd.read_csv(test_data)

    X_train = train_df.drop(columns=["num", "target"])
    y_train = train_df["target"]
    X_test = test_df.drop(columns=["num", "target"])
    y_test = test_df["target"]

    # Preprocessing
    numeric_features_cont = ["age", "trestbps", "chol", "thalach", "oldpeak"]
    numeric_features_discrete = ["ca"]
    categorical_features = ["cp", "restecg", "thal"]
    binary_features = ["sex", "fbs", "exang"]
    ordinal_features = ["slope"]

    numeric_transformer_cont = make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler()
    )
    numeric_transformer_discrete = make_pipeline(
        SimpleImputer(strategy="most_frequent"), StandardScaler()
    )
    categorical_transformer = make_pipeline(
        SimpleImputer(strategy="most_frequent"),
        OneHotEncoder(handle_unknown="ignore"),
    )
    binary_transformer = OneHotEncoder(drop="if_binary", dtype=int)
    ordinal_transformer = OrdinalEncoder(categories=[[1, 2, 3]])

    preprocessor = make_column_transformer(
        (numeric_transformer_cont, numeric_features_cont),
        (numeric_transformer_discrete, numeric_features_discrete),
        (categorical_transformer, categorical_features),
        (ordinal_transformer, ordinal_features),
        (binary_transformer, binary_features),
    )

    # Models to compare
    models = {
        "Dummy Classifier": DummyClassifier(),
        "Logistic Regression": make_pipeline(
            preprocessor, LogisticRegression(max_iter=1000, random_state=seed)
        ),
        "SVC": make_pipeline(preprocessor, SVC(random_state=seed)),
    }

    # 5-fold cross-validation on the training data
    classification_metrics = ["accuracy", "recall"]
    cv_results = {}
    for name, model in models.items():
        cv_results[name] = summarize_cv_scores(
            model, X_train, y_train, classification_metrics, cv=5
        )

    # Table 2: one row per score, one column per model and statistic
    cv_table = pd.concat(cv_results, axis=1)
    cv_table.columns = [f"{model} ({stat})" for model, stat in cv_table.columns]
    cv_table = cv_table.loc[["test_accuracy", "test_recall"]].rename(
        index={"test_accuracy": "Accuracy", "test_recall": "Recall"}
    )
    cv_table.index.name = "score"
    cv_table.to_csv(os.path.join(results_to, "cv_scores.csv"))

    # Fit the best model on all training data and evaluate on the test set
    best_model = models["Logistic Regression"]
    best_model.fit(X_train, y_train)
    y_pred = best_model.predict(X_test)

    # Table: logistic regression coefficients and odds ratios
    feature_names = best_model[:-1].get_feature_names_out()
    coefficients = best_model[-1].coef_[0]
    coef_table = pd.DataFrame(
        {
            "feature": [name.split("__")[1] for name in feature_names],
            "coefficient": coefficients,
            "odds_ratio": np.exp(coefficients),
        }
    )
    coef_table = coef_table.sort_values(
        "coefficient", key=abs, ascending=False
    ).round(3)
    coef_table.to_csv(os.path.join(results_to, "coefficients.csv"), index=False)
    
    cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

    cm_table = pd.DataFrame( cm, 
    
    index=["Actual No Disease", "Actual Disease"], 
    
    columns=["Predicted No Disease", "Predicted Disease"],
    
    )

    cm_table.to_csv(os.path.join(results_to, "confusion_matrix.csv"))

    test_scores = pd.DataFrame(
        {
            "metric": ["accuracy", "recall"],
            "score": [
                accuracy_score(y_test, y_pred),
                recall_score(y_test, y_pred),
            ],
        }
    ).round(3)
    test_scores.to_csv(os.path.join(results_to, "test_scores.csv"), index=False)

    # Save the fitted model
    with open(model_to, "wb") as f:
        pickle.dump(best_model, f)


if __name__ == "__main__":
    main()
