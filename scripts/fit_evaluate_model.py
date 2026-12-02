"""Fit classification model on train data, evaluate on test set, save metrics and plots."""
import click
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix
import altair as alt
from pathlib import Path


@click.command()
@click.option("--train-path", required=True, help="Cleaned train dataset path")
@click.option("--test-path", required=True, help="Cleaned test dataset path")
@click.option("--metric-table-out", required=True, help="Path to save evaluation metrics csv")
@click.option("--confusion-fig-out", required=True, help="Path to save confusion matrix png")
@click.option("--seed", type=int, required=True, help="Random seed for model")
def main(train_path, test_path, metric_table_out, confusion_fig_out, seed):
    train = pd.read_csv(train_path)
    test = pd.read_csv(test_path)
    X_train, y_train = train.drop(columns=["target"]), train["target"]
    X_test, y_test = test.drop(columns=["target"]), test["target"]

    model = LogisticRegression(random_state=seed, max_iter=1000)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    report = pd.DataFrame(classification_report(y_test, y_pred, output_dict=True)).T
    cm = confusion_matrix(y_test, y_pred)
    cm_df = pd.DataFrame(cm, columns=["pred_0", "pred_1"], index=["true_0", "true_1"]).reset_index()

    chart = alt.Chart(cm_df).mark_rect().encode(x="pred_0", y="true_0", color="pred_1")

    Path(metric_table_out).parent.mkdir(parents=True, exist_ok=True)
    Path(confusion_fig_out).parent.mkdir(parents=True, exist_ok=True)
    report.to_csv(metric_table_out)
    chart.save(confusion_fig_out)


if __name__ == "__main__":
    main()
