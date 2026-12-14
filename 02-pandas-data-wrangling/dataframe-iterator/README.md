# Pandas DataFrame Iterator

A Python data analysis project using `pandas` to practice iterating over DataFrame columns (`.items()`) and rows (`.itertuples()` and `.iterrows()`), assigning shipping priority, and exporting `iterated_orders.json`.

## Features
- Inspects columns and types using `DataFrame.items()`.
- Iterates cleanly over rows using `DataFrame.itertuples()` and compares with `DataFrame.iterrows()`.
- Computes shipping priority and exports enriched records to JSON.

## How to Run
```bash
uv pip install --python .venv\Scripts\python.exe pandas
.venv\Scripts\python.exe iterate_dataframe.py
```