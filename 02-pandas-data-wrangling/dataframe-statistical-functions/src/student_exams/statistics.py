"""Load and summarize student exam score data."""

from pathlib import Path
from typing import TypeAlias

import pandas as pd

SCORE_COLUMNS = ("math score", "reading score", "writing score")
Statistics: TypeAlias = dict[str, int | float]


def load_dataset(path: str | Path) -> pd.DataFrame:
    """Load a student exam CSV and validate its required columns and scores."""
    dataset = pd.read_csv(path)
    required_columns = {"gender", *SCORE_COLUMNS}
    missing_columns = required_columns.difference(dataset.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Dataset is missing required columns: {missing}")
    if dataset.empty:
        raise ValueError("Dataset contains no student records.")

    for column in SCORE_COLUMNS:
        dataset[column] = pd.to_numeric(dataset[column], errors="raise")
        scores = dataset[column].dropna()
        if ((scores < 0) | (scores > 100)).any():
            raise ValueError(f"Scores in '{column}' must be between 0 and 100.")

    return dataset


def calculate_quantile(scores: pd.Series, quantile: float) -> float:
    """Return a score quantile, where quantile must be between 0 and 1."""
    if not 0 <= quantile <= 1:
        raise ValueError("quantile must be between 0 and 1.")

    numeric_scores = pd.to_numeric(scores, errors="raise").dropna()
    if numeric_scores.empty:
        raise ValueError("Cannot calculate a quantile for an empty score series.")
    return float(numeric_scores.quantile(quantile))


def summarize_scores(scores: pd.Series) -> Statistics:
    """Calculate count, average, range, median, and quartiles for scores."""
    numeric_scores = pd.to_numeric(scores, errors="raise").dropna()
    if numeric_scores.empty:
        raise ValueError("Cannot summarize an empty score series.")

    return {
        "count": int(numeric_scores.count()),
        "mean": float(numeric_scores.mean()),
        "min": float(numeric_scores.min()),
        "max": float(numeric_scores.max()),
        "median": float(numeric_scores.median()),
        "q25": calculate_quantile(numeric_scores, 0.25),
        "q50": calculate_quantile(numeric_scores, 0.5),
        "q75": calculate_quantile(numeric_scores, 0.75),
    }


def analyze_dataset(dataset: pd.DataFrame) -> dict[str, Statistics]:
    """Summarize all supported exam score columns in a dataset."""
    missing_columns = set(SCORE_COLUMNS).difference(dataset.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Dataset is missing score columns: {missing}")
    return {column: summarize_scores(dataset[column]) for column in SCORE_COLUMNS}
