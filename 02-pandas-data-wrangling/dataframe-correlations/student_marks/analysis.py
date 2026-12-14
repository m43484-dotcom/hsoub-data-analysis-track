"""Load student marks and calculate subject correlations."""

from pathlib import Path

import pandas as pd
from pandas import DataFrame

SCORE_COLUMNS = ("Math", "Phy", "Lang")
REQUIRED_COLUMNS = ("Id", *SCORE_COLUMNS, "Pass")
DEFAULT_DATA_PATH = Path(__file__).resolve().parent / "data" / "stdMarks.csv"


def _validate_columns(data: DataFrame, required: tuple[str, ...]) -> None:
    missing = [column for column in required if column not in data.columns]
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(missing)}")


def _numeric_scores(data: DataFrame) -> DataFrame:
    _validate_columns(data, SCORE_COLUMNS)
    scores = data.loc[:, SCORE_COLUMNS].copy()
    for column in SCORE_COLUMNS:
        try:
            scores[column] = pd.to_numeric(scores[column], errors="raise")
        except (TypeError, ValueError) as error:
            raise ValueError(f"Score column '{column}' must contain numeric values") from error
    return scores


def load_student_marks(path: str | Path = DEFAULT_DATA_PATH) -> DataFrame:
    """Load the student marks CSV and validate its expected columns."""
    data = pd.read_csv(path)
    _validate_columns(data, REQUIRED_COLUMNS)
    _numeric_scores(data)
    return data


def pearson_correlations(data: DataFrame) -> DataFrame:
    """Return Pearson correlations between Math, Phy, and Lang scores."""
    return _numeric_scores(data).corr(method="pearson")
