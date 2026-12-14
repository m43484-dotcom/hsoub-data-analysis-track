# Pandas DataFrame Merger

A Python data analysis project using `pandas` to merge orders and customers datasets, compute `total_amount`, summarize revenue by customer tier, and export `merged_orders.json`.

## Features
- Loads relational JSON datasets (`orders.json` and `customers.json`) into DataFrames.
- Performs left joins using `pandas.merge` on `customer_id`.
- Aggregates order counts and revenue by customer tier and exports the merged output.

## How to Run
```bash
uv pip install --python .venv\Scripts\python.exe pandas
.venv\Scripts\python.exe merge_dataframes.py
```