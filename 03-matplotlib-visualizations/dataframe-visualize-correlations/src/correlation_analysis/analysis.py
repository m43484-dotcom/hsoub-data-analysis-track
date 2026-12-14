"""Load student marks and calculate Pearson correlations."""

from pathlib import Path

import pandas as pd

MARK_COLUMNS = ("Math", "Phy", "Lang")


def load_marks(csv_path: str | Path) -> pd.DataFrame:
    """Load marks from a CSV file, reporting any missing subject columns."""
    data = pd.read_csv(csv_path)
    missing_columns = [column for column in MARK_COLUMNS if column not in data.columns]
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise ValueError(f"CSV file is missing required mark columns: {missing}")
    return data


def calculate_correlations(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate the Pearson correlation matrix for the three mark columns."""
    missing_columns = [column for column in MARK_COLUMNS if column not in data.columns]
    if missing_columns:
        missing = ", ".join(missing_columns)
        raise ValueError(f"Data is missing required mark columns: {missing}")
    return data.loc[:, MARK_COLUMNS].corr(method="pearson")
