"""Load and summarize student exam score data."""

from pathlib import Path

import pandas as pd

SCORE_COLUMNS = {
    "math score": "Math",
    "reading score": "Reading",
    "writing score": "Writing",
}
REQUIRED_COLUMNS = {"gender", *SCORE_COLUMNS}


def load_data(path: str | Path) -> pd.DataFrame:
    """Load the CSV, normalize score columns, and validate its values."""
    data = pd.read_csv(path)
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"CSV is missing required columns: {missing}")

    data = data.rename(columns=SCORE_COLUMNS)
    score_columns = list(SCORE_COLUMNS.values())
    for column in score_columns:
        data[column] = pd.to_numeric(data[column], errors="raise")

    if data[["gender", *score_columns]].isna().any().any():
        raise ValueError("CSV contains missing values in required columns.")
    if not data[score_columns].apply(lambda values: values.between(0, 100)).all().all():
        raise ValueError("Exam scores must be between 0 and 100.")

    return data


def summarize_scores(data: pd.DataFrame) -> pd.DataFrame:
    """Return count, minimum, maximum, mean, median, sample std, and mode."""
    score_columns = list(SCORE_COLUMNS.values())
    missing_columns = set(score_columns).difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"DataFrame is missing score columns: {missing}")
    if data.empty:
        raise ValueError("Cannot summarize an empty dataset.")

    scores = data[score_columns]
    return pd.DataFrame(
        {
            "Math": [
                scores["Math"].count(),
                scores["Math"].min(),
                scores["Math"].max(),
                scores["Math"].mean(),
                scores["Math"].median(),
                scores["Math"].std(),
                scores["Math"].mode().iloc[0],
            ],
            "Reading": [
                scores["Reading"].count(),
                scores["Reading"].min(),
                scores["Reading"].max(),
                scores["Reading"].mean(),
                scores["Reading"].median(),
                scores["Reading"].std(),
                scores["Reading"].mode().iloc[0],
            ],
            "Writing": [
                scores["Writing"].count(),
                scores["Writing"].min(),
                scores["Writing"].max(),
                scores["Writing"].mean(),
                scores["Writing"].median(),
                scores["Writing"].std(),
                scores["Writing"].mode().iloc[0],
            ],
        },
        index=["Count", "Min", "Max", "Mean", "Median", "Std", "Mode"],
    )
