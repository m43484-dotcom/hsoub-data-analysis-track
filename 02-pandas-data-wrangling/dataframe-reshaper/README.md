# Pandas DataFrame Reshaper

A Python data analysis project using `pandas` to reshape long-format sales JSON data into a wide monthly pivot table (`pivot_table`), compute two-month totals, unpivot back with `melt`, and export `sales_wide.json`.

## Features
- Loads long-format sales records with `pandas.read_json`.
- Reshapes rows and columns with `pivot_table` and handles missing combinations using `fill_value=0`.
- Demonstrates unpivoting back to long format with `melt` and exports the wide table to JSON.

## How to Run
```bash
uv pip install --python .venv\Scripts\python.exe pandas
.venv\Scripts\python.exe reshape_dataframes.py
```