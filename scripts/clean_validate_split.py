"""Clean, validate and split the Cleveland heart disease dataset."""

import pandas as pd
import pandera.pandas as pa
import click
from pathlib import Path
from sklearn.model_selection import train_test_split
import csv

cols = [
    "age", "sex", "cp", "trestbps", "chol", "fbs", "restecg", "thalach", "exang", "oldpeak", "slope", "ca", "thal", "num"]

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
    df = pd.read_csv(input_path, header=None, names=cols, na_values="?", skip_blank_lines=False)
    print("Check 1 passed: Correct data file format.")

    # Check 2: Correct column names
    if list(df.columns) != cols:
        raise ValueError("Incorrect column names.")

    print("Check 2 passed: Correct column names.")

    # Check 3: No empty observations
    if df.isna().all(axis=1).any():
        raise ValueError("Empty observations found.")

    print("Check 3 passed: No empty observations.")

    # Check 4: No duplicate observations
    if df.duplicated().any():
        raise ValueError("Duplicate observations found.")

    print("Check 4 passed: No duplicate observations.")

    # Check 5: Missing values within expected limits
    missing_limits = {col: 0 for col in cols}
    missing_limits["ca"] = 4
    missing_limits["thal"] = 2

    for col in cols:
        if df[col].isna().sum() > missing_limits[col]:
            raise ValueError(f"Too many missing values in {col}.")

    print("Check 5 passed: Missing values within expected limits.")

    # Check 6: Correct data types
    schema = pa.DataFrameSchema({
        col: pa.Column(
            int if col == "num" else float,
            nullable=col in ["ca", "thal"]
        )
        for col in cols
    })

    schema.validate(df)

    print("Check 6 passed: Correct data types.")

    # Check 7: No anomalous numerical values
    valid_ranges = {
        "age": (18, 120),
        "trestbps": (50, 250),
        "chol": (50, 700),
        "thalach": (30, 250),
        "oldpeak": (0, 10)
    }

    for col, (lower, upper) in valid_ranges.items():
        if not df[col].between(lower, upper).all():
            raise ValueError(f"Anomalous values found in {col}.")

    print("Check 7 passed: No anomalous numerical values.")

    # Check 8: Correct categorical levels
    valid_categories = {
        "sex": [0, 1],
        "cp": [1, 2, 3, 4],
        "fbs": [0, 1],
        "restecg": [0, 1, 2],
        "exang": [0, 1],
        "slope": [1, 2, 3],
        "ca": [0, 1, 2, 3],
        "thal": [3, 6, 7],
        "num": [0, 1, 2, 3, 4]
    }

    for col, levels in valid_categories.items():
        if not df[col].dropna().isin(levels).all():
            raise ValueError(f"Invalid categories found in {col}.")

    print("Check 8 passed: Correct categorical levels.")

    # Check 9: Expected target distribution
    target = (df["num"] > 0).astype(int)
    proportions = target.value_counts(normalize=True)

    if len(proportions) != 2 or not proportions.between(0.3, 0.7).all():
        raise ValueError("Unexpected target distribution.")

    print("Check 9 passed: Expected target distribution.")

if __name__ == "__main__":
    main()