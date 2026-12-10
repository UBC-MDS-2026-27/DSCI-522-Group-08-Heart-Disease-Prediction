"""Clean, validate and split the Cleveland heart disease dataset."""

import pandas as pd
import pandera.pandas as pa
import click
from pathlib import Path
from sklearn.model_selection import train_test_split
import csv
import numpy as np

cols = [
    "age",
    "sex",
    "cp",
    "trestbps",
    "chol",
    "fbs",
    "restecg",
    "thalach",
    "exang",
    "oldpeak",
    "slope",
    "ca",
    "thal",
    "num",
]


@click.command()
@click.option("--input-path", required=True, help="Path to the raw dataset.")
@click.option("--output-path", required=True, help="Folder to save the processed data.")
@click.option("--seed", default=123, type=int, help="Random seed for splitting.")
def main(input_path, output_path, seed):
    # Check 1: Correct data file format
    with open(input_path, newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            if row and len(row) != len(cols):
                raise ValueError("Incorrect number of columns.")
    df = pd.read_csv(
        input_path, header=None, names=cols, na_values="?", skip_blank_lines=False
    )

    print("Check 1 passed: Correct data file format.")

    # Validation rules for Checks 2–8
    missing_limits = {col: 0 for col in cols}
    missing_limits["ca"] = 4
    missing_limits["thal"] = 2

    valid_ranges = {
        "age": (18, 120),
        "trestbps": (50, 250),
        "chol": (50, 700),
        "thalach": (30, 250),
        "oldpeak": (0, 10),
    }

    valid_categories = {
        "sex": [0, 1],
        "cp": [1, 2, 3, 4],
        "fbs": [0, 1],
        "restecg": [0, 1, 2],
        "exang": [0, 1],
        "slope": [1, 2, 3],
        "ca": [0, 1, 2, 3],
        "thal": [3, 6, 7],
        "num": [0, 1, 2, 3, 4],
    }

    # Define column validation rules

    columns = {}

    for col in cols:
        checks = [
            pa.Check(
                lambda series, limit=missing_limits[col]: series.isna().sum() <= limit,
                ignore_na=False,
                error="Too many missing values.",
            )
        ]

        if col in valid_ranges:
            checks.append(pa.Check.in_range(*valid_ranges[col]))

        if col in valid_categories:
            checks.append(pa.Check.isin(valid_categories[col]))
            checks.append(
                pa.Check(
                    lambda series: series.nunique() > 1,
                    error="Only one category found.",
                )
            )

        columns[col] = pa.Column(
            int if col == "num" else float,
            nullable=col in ["ca", "thal"],
            checks=checks,
        )

    # Checks 2–8: Pandera validation schema
    schema = pa.DataFrameSchema(
        columns,
        strict=True,
        ordered=True,
        unique=cols,
        checks=pa.Check(
            lambda data: ~data.isna().all(axis=1),
            ignore_na=False,
            error="Empty observations found.",
        ),
    )

    schema.validate(df)

    print("Check 2 passed: Correct column names.")
    print("Check 3 passed: No empty observations.")
    print("Check 4 passed: No duplicate observations.")
    print("Check 5 passed: Missing values within expected limits.")
    print("Check 6 passed: Correct data types.")
    print("Check 7 passed: No anomalous numerical values.")
    print("Check 8 passed: Correct categorical levels.")

    # Check 9: Expected target distribution
    target_schema = pa.DataFrameSchema(
        checks=pa.Check(
            lambda data: (
                (data["num"] > 0)
                .value_counts(normalize=True)
                .reindex([False, True], fill_value=0)
                .between(0.3, 0.7)
                .all()
            ),
            error="Unexpected target distribution.",
        )
    )

    target_schema.validate(df)

    print("Check 9 passed: Expected target distribution.")

    # Split into train and test sets before the correlation checks,
    # so the test set is not used for validation
    train_df, test_df = train_test_split(
        df, test_size=0.2, stratify=df["num"] > 0, random_state=seed
    )

     # Binary target for modelling: 1 = heart disease (num > 0), 0 = no disease
    train_df = train_df.assign(target=(train_df["num"] > 0).astype(int))
    test_df = test_df.assign(target=(test_df["num"] > 0).astype(int))

    # Absolute correlations between all columns in the training data
    corr = train_df.corr().abs()

    # Check 10: No anomalous correlations between the target and features
    target_corr = corr["target"].drop(["num", "target"])
    if (target_corr > 0.9).any():
        raise ValueError("Feature-target correlation exceeds the acceptable threshold.")

    print("Check 10 passed: No anomalous correlations between target and features.")

    # Check 11: No anomalous correlations between features
    feature_corr = corr.drop(index=["num", "target"], columns=["num", "target"])
    
    # np.eye makes a True diagonal; ~ flips it so the diagonal (always 1) is ignored
    off_diagonal = feature_corr.where(~np.eye(len(feature_corr), dtype=bool))
    if (off_diagonal > 0.9).any().any():
        raise ValueError(
            "Feature-feature correlation exceeds the acceptable threshold."
        )

    print("Check 11 passed: No anomalous correlations between features.")

   
    # Save the train and test sets
    output_dir = Path(output_path)
    output_dir.mkdir(parents=True, exist_ok=True)
    train_df.to_csv(output_dir / "train.csv", index=False)
    test_df.to_csv(output_dir / "test.csv", index=False)


if __name__ == "__main__":
    main()
