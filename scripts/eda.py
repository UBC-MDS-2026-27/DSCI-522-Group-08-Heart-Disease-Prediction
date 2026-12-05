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

    # Figure 1: first 6 exploratory charts
    plot1 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("sex:N", title="Sex (0 = Female, 1 = Male)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Sex")
    plot2 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("age:Q", bin=True, title="Age (years)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Age")
    plot3 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("cp:N", title="Chest Pain Type (1–4)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Chest Pain Type")
    plot4 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("trestbps:Q", bin=True, title="Resting Blood Pressure (mm Hg)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Resting Blood Pressure")
    plot5 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("chol:Q", bin=True, title="Cholesterol (mg/dL)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Cholesterol")
    plot6 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("fbs:N", title="Fasting Blood Sugar (0 = Normal, 1 = High)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Fasting Blood Sugar")

    figure1 = (plot1 | plot2 | plot3) & (plot4 | plot5 | plot6)
    figure1.save(os.path.join(figure_to, "eda_proportions_part1.png"))


    # Figure 2: the other 6 exploratory charts
    plot7 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("thalach:Q", bin=True, title="Maximum Heart Rate (bpm)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Maximum Heart Rate")
    plot8 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("restecg:N", title="Resting ECG Result"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Resting ECG")
    plot9 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("exang:N", title="Exercise-Induced Angina (0 = No, 1 = Yes)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Exercise-Induced Angina")
    plot10 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("oldpeak:Q", bin=True, title="ST Depression (Oldpeak)"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by ST Depression")
    plot11 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("slope:N", title="Slope of Peak Exercise ST Segment"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by ST Slope")
    plot12 = alt.Chart(train_data).mark_bar().encode(
        x=alt.X("ca:N", title="Number of Major Vessels"),
        y=alt.Y("mean(target):Q", title="Proportion with heart disease"),
    ).properties(title="Heart Disease Proportion by Number of Major Vessels")

    figure2 = (plot7 | plot8 | plot9) & (plot10 | plot11 | plot12)
    figure2.save(os.path.join(figure_to, "eda_proportions_part2.png"))

if __name__ == "__main__":
    main()
