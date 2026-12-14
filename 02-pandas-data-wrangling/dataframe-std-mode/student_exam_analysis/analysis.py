"""Load, validate, summarize, and visualize student exam scores."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

SCORE_COLUMNS = ("math score", "reading score", "writing score")
REQUIRED_COLUMNS = ("gender", *SCORE_COLUMNS)


def validate_data(data: pd.DataFrame) -> pd.DataFrame:
    """Validate the required fields and return a normalized copy."""
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(data.columns))
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")
    if data.empty:
        raise ValueError("The dataset contains no records.")

    clean = data.copy()
    if clean["gender"].isna().any() or clean["gender"].astype(str).str.strip().eq("").any():
        raise ValueError("The gender column contains missing or blank values.")

    for column in SCORE_COLUMNS:
        try:
            clean[column] = pd.to_numeric(clean[column], errors="raise")
        except (TypeError, ValueError) as error:
            raise ValueError(f"The {column!r} column must contain numeric scores.") from error
        if clean[column].isna().any():
            raise ValueError(f"The {column!r} column contains missing scores.")
        if not clean[column].between(0, 100).all():
            raise ValueError(f"Scores in {column!r} must be between 0 and 100.")

    return clean


def load_data(path: str | Path) -> pd.DataFrame:
    """Read a CSV file and validate its exam-score columns."""
    return validate_data(pd.read_csv(path))


def analyze_data(data: pd.DataFrame) -> dict[str, Any]:
    """Calculate dataset quality details and descriptive statistics."""
    clean = validate_data(data)
    subject_statistics: dict[str, dict[str, Any]] = {}

    for column in SCORE_COLUMNS:
        scores = clean[column]
        subject_statistics[column] = {
            "mean": float(scores.mean()),
            "median": float(scores.median()),
            "standard_deviation": float(scores.std(ddof=1)) if len(scores) > 1 else None,
            "mode": [int(value) if float(value).is_integer() else float(value) for value in scores.mode()],
            "minimum": float(scores.min()),
            "maximum": float(scores.max()),
        }

    gender_statistics = []
    for gender, group in clean.groupby("gender", sort=True):
        row: dict[str, Any] = {"gender": str(gender), "students": int(len(group))}
        row.update({column: float(group[column].mean()) for column in SCORE_COLUMNS})
        gender_statistics.append(row)

    return {
        "dataset": {
            "students": int(len(clean)),
            "columns": [str(column) for column in clean.columns],
            "missing_values": int(clean.isna().sum().sum()),
            "duplicate_rows": int(clean.duplicated().sum()),
        },
        "subject_statistics": subject_statistics,
        "average_scores_by_gender": gender_statistics,
        "score_correlations": clean[list(SCORE_COLUMNS)].corr().to_dict(),
    }


def write_outputs(
    data: pd.DataFrame,
    output_dir: str | Path,
    *,
    create_plots: bool = True,
) -> dict[str, Any]:
    """Write the JSON summary, gender table, and optional PNG charts."""
    clean = validate_data(data)
    results = analyze_data(clean)
    destination = Path(output_dir)
    destination.mkdir(parents=True, exist_ok=True)

    with (destination / "summary.json").open("w", encoding="utf-8") as file:
        json.dump(results, file, indent=2, ensure_ascii=False, allow_nan=False)

    pd.DataFrame(results["average_scores_by_gender"]).to_csv(
        destination / "average_scores_by_gender.csv", index=False
    )

    if create_plots:
        _write_score_distribution_plot(clean, destination / "score_distributions.png")
        _write_gender_comparison_plot(
            results["average_scores_by_gender"],
            destination / "average_scores_by_gender.png",
        )

    return results


def _write_score_distribution_plot(data: pd.DataFrame, destination: Path) -> None:
    figure, axis = plt.subplots(figsize=(8, 5))
    axis.boxplot([data[column] for column in SCORE_COLUMNS])
    axis.set_xticks(range(1, len(SCORE_COLUMNS) + 1), SCORE_COLUMNS)
    axis.set(title="Student exam score distributions", ylabel="Score (0-100)")
    axis.grid(axis="y", alpha=0.25)
    figure.tight_layout()
    figure.savefig(destination, dpi=160)
    plt.close(figure)


def _write_gender_comparison_plot(
    averages: list[dict[str, Any]], destination: Path
) -> None:
    frame = pd.DataFrame(averages).set_index("gender")
    palette = plt.get_cmap("tab10").colors
    axis = frame[list(SCORE_COLUMNS)].T.plot(
        kind="bar",
        figsize=(8, 5),
        color=[palette[index % len(palette)] for index in range(len(frame))],
    )
    axis.set(title="Average exam scores by gender", xlabel="Subject", ylabel="Average score")
    axis.set_ylim(0, 100)
    axis.legend(title="Gender")
    axis.grid(axis="y", alpha=0.25)
    axis.tick_params(axis="x", rotation=0)
    axis.figure.tight_layout()
    axis.figure.savefig(destination, dpi=160)
    plt.close(axis.figure)
