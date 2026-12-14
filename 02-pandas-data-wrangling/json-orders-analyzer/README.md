# Pandas JSON Orders Analyzer

A Python data analysis project using `pandas` to load JSON order records, compute `total_amount`, filter high-value orders, summarize sales by city and category, and export `category_summary.json`.

## Features
- Loads JSON records into a `pandas` DataFrame using `pandas.read_json`.
- Creates calculated columns and filters orders with boolean conditions.
- Aggregates order counts and revenue by `city` and `category`, exporting results to JSON.

## How to Run
```bash
uv pip install --python .venv\Scripts\python.exe pandas
.venv\Scripts\python.exe json_analyzer.py
```