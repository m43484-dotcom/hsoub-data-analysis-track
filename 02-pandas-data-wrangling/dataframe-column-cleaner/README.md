# Pandas DataFrame Column Cleaner

A Python data analysis project using `pandas` to clean and standardize column names on student exam scores (`1,000` records across `Gender`, `Math Score`, `Reading Score`, and `Writing Score`), calculate each student's average score, summarize performance by gender, and export `cleaned_students_exams.csv`.

## Sample Data Preview (Before Cleaning)

| | Gender | Math Score | Reading Score | Writing Score |
| :---: | :---: | :---: | :---: | :---: |
| **0** | female | 72 | 72 | 74 |
| **1** | female | 69 | 90 | 88 |
| **2** | female | 90 | 95 | 93 |
| **3** | male | 47 | 57 | 44 |
| **4** | male | 76 | 78 | 75 |

## Features
- Standardizes column headers (`gender`, `math_score`, `reading_score`, `writing_score`) and adds `average_score`.
- Summarizes average scores by gender (`69.57` for female vs. `65.84` for male).
- Exports the cleaned dataset to `cleaned_students_exams.csv`.

## How to Run
```bash
uv pip install --python .venv\Scripts\python.exe pandas numpy
.venv\Scripts\python.exe clean_columns.py
```