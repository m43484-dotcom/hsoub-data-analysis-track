# Pandas CSV Analyzer

A data analysis project using `pandas` to load CSV order records, engineer a `total_amount` column, filter high-value orders, summarize sales by city and category, and export `category_report.csv`.

## Features
- Loads and inspects tabular CSV data with `pandas.read_csv`.
- Creates calculated columns and filters rows using boolean conditions.
- Aggregates revenue and order counts via `groupby` and exports summary CSV reports.

## How to Run
```bash
pip install pandas
python pandas_analyzer.py
```