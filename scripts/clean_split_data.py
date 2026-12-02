"""Load raw heart disease data, clean, validate, create binary target, split into train/test set."""
import click
import pandas as pd
from sklearn.model_selection import train_test_split
from pathlib import Path


@click.command()
@click.option("--input-path", required=True, help="Path to raw .data file in data/raw")
@click.option("--train-out", required=True, help="Output path for cleaned train csv")
@click.option("--test-out", required=True, help="Output path for cleaned test csv")
@click.option("--seed", type=int, required=True, help="Random seed for train/test split")
def main(input_path, train_out, test_out, seed):
    col_names = [
        "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
        "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"
    ]
    df = pd.read_csv(input_path, names=col_names, na_values="?")

    # 二分类：0=无心脏病，1-4合并为1患病
    df["target"] = (df["num"] > 0).astype(int)
    df = df.drop(columns=["num"])

    train_df, test_df = train_test_split(
        df, test_size=0.2, random_state=seed, stratify=df["target"]
    )

    Path(train_out).parent.mkdir(parents=True, exist_ok=True)
    Path(test_out).parent.mkdir(parents=True, exist_ok=True)
    train_df.to_csv(train_out, index=False)
    test_df.to_csv(test_out, index=False)


if __name__ == "__main__":
    main()
