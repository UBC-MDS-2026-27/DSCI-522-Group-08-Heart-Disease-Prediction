import altair as alt
import pandas as pd


def proportion_plot(data, column, column_type, x_title, title):
    """
    Make a bar chart of the proportion of patients with heart disease
    for each value (or binned range) of one column.

    Parameters
    ----------
    data : pandas.DataFrame
        Data with the column to plot and a 0/1 column called "target".
    column : str
        Name of the column to put on the x-axis.
    column_type : str
        "N" for a categorical column (one bar per value), or
        "Q" for a numeric column (values are grouped into bins).
    x_title : str
        Title for the x-axis.
    title : str
        Title for the chart.

    Returns
    -------
    altair.LayerChart
        Bar chart with the proportion of heart disease on the y-axis,
        and a text label with the number of patients above each bar.

    Examples
    --------
    >>> proportion_plot(train_data, "sex", "N", "Sex", "Heart Disease Proportion by Sex")
    """
    if not isinstance(data, pd.DataFrame):
        raise TypeError("data must be a pandas DataFrame.")
    if column not in data.columns:
        raise ValueError(f"Column '{column}' is not in the data.")
    if "target" not in data.columns:
        raise ValueError("The data must have a 'target' column.")
    if column_type not in ["N", "Q"]:
        raise ValueError("column_type must be 'N' or 'Q'.")

    x = alt.X(f"{column}:{column_type}", title=x_title, bin=(column_type == "Q"))
    y = alt.Y("mean(target):Q", title="Proportion with heart disease")

    base = alt.Chart(data).encode(x=x, y=y)
    bars = base.mark_bar()
    counts = base.mark_text(dy=-6, fontSize=10).encode(text=alt.Text("count():Q"))

    return alt.layer(bars, counts).properties(title=title)
