"""Explore the training data.

Saves a table of the class proportions and two figures
of the proportion of patients with heart disease by clinical measurement.
"""

import os

import altair as alt
import click
import pandas as pd


@click.command()
@click.option("--training-data", required=True, help="Path to the training data (.csv).")
@click.option("--table-to", required=True, help="Folder to save the table in.")
@click.option("--figure-to", required=True, help="Folder to save the figures in.")

def main(training_data, table_to, figure_to):
    
    """Save the class proportions table and the exploratory figures."""
    # read the training data
    train_data = pd.read_csv(training_data)

    # make the output folders if they don't exist
    os.makedirs(table_to, exist_ok=True)
    os.makedirs(figure_to, exist_ok=True)

    # Table 1: proportion of patients with and without heart disease
    class_frequencies = train_data["target"].value_counts(normalize=True)
    class_frequencies.rename("training_proportion").to_csv(
        os.path.join(table_to, "class_proportions.csv")
    )


if __name__ == "__main__":
    main()