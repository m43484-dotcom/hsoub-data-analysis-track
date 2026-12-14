# CSV Sales Analyzer

A lightweight Python script that reads raw retail order records from a CSV file, calculates total revenue and top-performing cities, and exports a clean summary CSV report.

## Features
- Parses structured CSV records safely using `csv.DictReader`.
- Computes order totals, overall revenue, and city-level performance.
- Exports a sorted summary report (`city_summary.csv`) via `csv.writer`.

## How to Run
```bash
python analyzer.py
```