"""Explore the training data.

Saves a table of the class proportions and two figures
of the proportion of patients with heart disease by clinical measurement.
"""

import os
import sys

import click
import pandas as pd

sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
from src.proportion_plot import proportion_plot


@click.command()
@click.option(
    "--training-data", required=True, help="Path to the training data (.csv)."
)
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

    # Figure 1: first 6 exploratory charts
    plot1 = proportion_plot(
        train_data,
        "sex",
        "N",
        "Sex (0 = Female, 1 = Male)",
        "Heart Disease Proportion by Sex",
    )
    plot2 = proportion_plot(
        train_data, "age", "Q", "Age (years)", "Heart Disease Proportion by Age"
    )
    plot3 = proportion_plot(
        train_data,
        "cp",
        "N",
        "Chest Pain Type (1–4)",
        "Heart Disease Proportion by Chest Pain Type",
    )
    plot4 = proportion_plot(
        train_data,
        "trestbps",
        "Q",
        "Resting Blood Pressure (mm Hg)",
        "Heart Disease Proportion by Resting Blood Pressure",
    )
    plot5 = proportion_plot(
        train_data,
        "chol",
        "Q",
        "Cholesterol (mg/dL)",
        "Heart Disease Proportion by Cholesterol",
    )
    plot6 = proportion_plot(
        train_data,
        "fbs",
        "N",
        "Fasting Blood Sugar (0 = Normal, 1 = High)",
        "Heart Disease Proportion by Fasting Blood Sugar",
    )

    figure1 = (plot1 | plot2 | plot3) & (plot4 | plot5 | plot6)
    figure1.save(os.path.join(figure_to, "eda_proportions_part1.png"))

    # Figure 2: the other 6 exploratory charts
    plot7 = proportion_plot(
        train_data,
        "thalach",
        "Q",
        "Maximum Heart Rate (bpm)",
        "Heart Disease Proportion by Maximum Heart Rate",
    )
    plot8 = proportion_plot(
        train_data,
        "restecg",
        "N",
        "Resting ECG Result",
        "Heart Disease Proportion by Resting ECG",
    )
    plot9 = proportion_plot(
        train_data,
        "exang",
        "N",
        "Exercise-Induced Angina (0 = No, 1 = Yes)",
        "Heart Disease Proportion by Exercise-Induced Angina",
    )
    plot10 = proportion_plot(
        train_data,
        "oldpeak",
        "Q",
        "ST Depression (Oldpeak)",
        "Heart Disease Proportion by ST Depression",
    )
    plot11 = proportion_plot(
        train_data,
        "slope",
        "N",
        "Slope of Peak Exercise ST Segment",
        "Heart Disease Proportion by ST Slope",
    )
    plot12 = proportion_plot(
        train_data,
        "ca",
        "N",
        "Number of Major Vessels",
        "Heart Disease Proportion by Number of Major Vessels",
    )
    plot13 = proportion_plot(
        train_data,
        "thal",
        "N",
        "Thallium Scan (3 = Normal, 6 = Fixed, 7 = Reversible)",
        "Heart Disease Proportion by Thallium Scan",
    )

    figure2 = (plot7 | plot8 | plot9) & (plot10 | plot11 | plot12) & plot13
    figure2.save(os.path.join(figure_to, "eda_proportions_part2.png"))


if __name__ == "__main__":
    main()
