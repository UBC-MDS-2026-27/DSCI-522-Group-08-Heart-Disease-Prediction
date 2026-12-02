"""Generate exploratory figures and summary tables from training data, save outputs to results/."""
import click
import pandas as pd
import altair as alt
from pathlib import Path


@click.command()
@click.option("--train-path", required=True, help="Path to cleaned train dataset")
@click.option("--fig-out", required=True, help="Output path for EDA figure (.png)")
@click.option("--table-out", required=True, help="Output path for summary table (.csv)")
def main(train_path, fig_out, table_out):
    train_df = pd.read_csv(train_path)
    summary_table = train_df.describe().reset_index()

    chart = alt.Chart(train_df).mark_point().encode(
        x="age",
        y="thalach",
        color="target:N"
    ).properties(width=400, height=300)

    Path(fig_out).parent.mkdir(parents=True, exist_ok=True)
    Path(table_out).parent.mkdir(parents=True, exist_ok=True)
    chart.save(fig_out)
    summary_table.to_csv(table_out, index=False)


if __name__ == "__main__":
    main()
