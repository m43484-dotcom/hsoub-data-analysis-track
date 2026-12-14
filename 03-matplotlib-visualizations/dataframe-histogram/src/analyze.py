"""Summarize the student exam datasets and plot the original scores."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

import matplotlib.pyplot as plt
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data" / "raw"
SCORE_COLUMNS = ("math score", "reading score", "writing score")
REQUIRED_COLUMNS = ("gender", *SCORE_COLUMNS)


def summarize_frame(frame: pd.DataFrame) -> dict[str, Any]:
    """Return row, gender, and score-quality summaries for a dataset."""
    missing_columns = [column for column in REQUIRED_COLUMNS if column not in frame]
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(missing_columns)}")

    scores: dict[str, dict[str, int | float | None]] = {}
    for column in SCORE_COLUMNS:
        raw_scores = frame[column]
        numeric_scores = pd.to_numeric(raw_scores, errors="coerce")
        valid_scores = numeric_scores.dropna()
        scores[column] = {
            "missing": int(raw_scores.isna().sum()),
            "non_numeric": int((raw_scores.notna() & numeric_scores.isna()).sum()),
            "out_of_range": int(((numeric_scores < 0) | (numeric_scores > 100)).sum()),
            "minimum": float(valid_scores.min()) if not valid_scores.empty else None,
            "maximum": float(valid_scores.max()) if not valid_scores.empty else None,
        }

    gender_counts = frame["gender"].fillna("(missing)").value_counts().to_dict()
    return {
        "rows": int(len(frame)),
        "gender_counts": {str(gender): int(count) for gender, count in gender_counts.items()},
        "scores": scores,
    }


def read_dataset(path: Path) -> pd.DataFrame:
    """Read a CSV and verify that it has the expected columns."""
    frame = pd.read_csv(path)
    summarize_frame(frame)
    return frame


def save_histograms(frame: pd.DataFrame, output_path: Path) -> None:
    """Save score distributions and gender counts for the original dataset."""
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    bins = range(0, 110, 10)

    for axis, column in zip(axes.flat[:3], SCORE_COLUMNS):
        scores = pd.to_numeric(frame[column], errors="coerce").dropna()
        axis.hist(scores, bins=bins, edgecolor="white")
        axis.set(title=column.title(), xlabel="Score", ylabel="Students")
        axis.set_xlim(0, 100)

    frame["gender"].fillna("(missing)").value_counts().plot.bar(
        ax=axes.flat[3], color="#5b8db8"
    )
    axes.flat[3].set(title="Gender", xlabel="Gender", ylabel="Students")
    figure.tight_layout()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(figure)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--clean-data",
        type=Path,
        default=DATA_DIR / "Students_exams.csv",
        help="Path to the original CSV dataset.",
    )
    parser.add_argument(
        "--error-data",
        type=Path,
        default=DATA_DIR / "Students_exams_error.csv",
        help="Path to the CSV dataset containing errors.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "outputs",
        help="Directory for generated summary and chart files.",
    )
    args = parser.parse_args()

    datasets = {
        "original": read_dataset(args.clean_data),
        "with_errors": read_dataset(args.error_data),
    }
    summary = {
        name: summarize_frame(frame)
        for name, frame in datasets.items()
    }

    args.output_dir.mkdir(parents=True, exist_ok=True)
    summary_path = args.output_dir / "summary.json"
    summary_path.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    chart_path = args.output_dir / "score_histograms.png"
    save_histograms(datasets["original"], chart_path)

    print(f"Summary saved to: {summary_path}")
    print(f"Histogram saved to: {chart_path}")


if __name__ == "__main__":
    main()
