# Run the entire analysis pipeline and publish the report
all: publish

# Download the raw heart disease dataset
data/raw/processed.cleveland.data: scripts/download.py
	uv run python scripts/download.py --url "https://archive.ics.uci.edu/static/public/45/heart+disease.zip" --filename-in-zip processed.cleveland.data --write-to data/raw/processed.cleveland.data

# Clean, validate and split the raw data
data/processed/train.csv data/processed/test.csv &: data/raw/processed.cleveland.data scripts/clean_validate_split.py
	uv run python scripts/clean_validate_split.py --input-path data/raw/processed.cleveland.data --output-path data/processed --seed 123

# Generate the EDA table and figures
results/tables/class_proportions.csv results/figures/eda_proportions_part1.png results/figures/eda_proportions_part2.png &: data/processed/train.csv scripts/eda.py src/proportion_plot.py
	uv run python scripts/eda.py --training-data data/processed/train.csv --table-to results/tables --figure-to results/figures

# Fit and evaluate models and save the results
results/cv_scores.csv results/test_scores.csv results/logreg_model.pickle results/confusion_matrix.csv results/coefficients.csv &: data/processed/train.csv data/processed/test.csv scripts/fit_evaluate_model.py src/create_confusion_matrix.py src/summarize_cv_scores.py
	uv run python scripts/fit_evaluate_model.py --train-data data/processed/train.csv --test-data data/processed/test.csv --results-to results --model-to results/logreg_model.pickle --seed 123

# Render the final analysis report
analysis/heart_disease_analysis.html: analysis/heart_disease_analysis.qmd \
	analysis/references.bib \
	data/processed/train.csv \
	data/processed/test.csv \
	results/tables/class_proportions.csv \
	results/figures/eda_proportions_part1.png \
	results/figures/eda_proportions_part2.png \
	results/coefficients.csv \
	results/cv_scores.csv \
	results/test_scores.csv \
    results/confusion_matrix.csv
	uv run quarto render analysis/heart_disease_analysis.qmd

# Publish the rendered report to GitHub Pages
publish: analysis/heart_disease_analysis.html results/logreg_model.pickle
	mkdir -p docs
	cp analysis/heart_disease_analysis.html docs/index.html

# Remove generated data, results and rendered report
clean:
	rm -f data/raw/processed.cleveland.data
	rm -f data/processed/train.csv data/processed/test.csv
	rm -f results/tables/class_proportions.csv
	rm -f results/figures/eda_proportions_part1.png
	rm -f results/figures/eda_proportions_part2.png
	rm -f results/coefficients.csv
	rm -f results/cv_scores.csv results/test_scores.csv
	rm -f results/confusion_matrix.csv
	rm -f results/logreg_model.pickle
	rm -f analysis/heart_disease_analysis.html

.PHONY: all clean publish
