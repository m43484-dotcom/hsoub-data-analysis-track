"""Quality checks and visualizations for the supplied student exam datasets."""

from __future__ import annotations

import argparse
from pathlib import Path
from typing import Sequence

import matplotlib.pyplot as plt
import pandas as pd


ROOT_DIR = Path(__file__).resolve().parents[1]
DEFAULT_DATA_DIR = ROOT_DIR / "data" / "raw"
DEFAULT_OUTPUT_DIR = ROOT_DIR / "outputs"
SCORE_COLUMNS = ("math score", "reading score", "writing score")
REQUIRED_COLUMNS = ("gender", *SCORE_COLUMNS)


def load_dataset(path: Path) -> pd.DataFrame:
    """Load a dataset and verify that it has the expected fields."""
    frame = pd.read_csv(path)
    missing_columns = sorted(set(REQUIRED_COLUMNS) - set(frame.columns))
    if missing_columns:
        raise ValueError(f"{path} is missing required columns: {', '.join(missing_columns)}")
    return frame


def summarize_dataset(frame: pd.DataFrame, dataset_name: str) -> dict[str, int | str]:
    """Summarize missing data, duplicate records, and invalid exam scores."""
    invalid_scores = 0
    for column in SCORE_COLUMNS:
        numeric_scores = pd.to_numeric(frame[column], errors="coerce")
        non_numeric = numeric_scores.isna() & frame[column].notna()
        out_of_range = numeric_scores.notna() & ~numeric_scores.between(0, 100)
        invalid_scores += int(non_numeric.sum() + out_of_range.sum())

    return {
        "dataset": dataset_name,
        "rows": len(frame),
        "columns": len(frame.columns),
        "missing_cells": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
        "invalid_score_cells": invalid_scores,
    }


def compare_datasets(reference: pd.DataFrame, supplied: pd.DataFrame) -> pd.DataFrame:
    """List cells that differ between row-aligned datasets."""
    if len(reference) != len(supplied):
        raise ValueError(
            "Datasets must have the same number of rows for row-by-row comparison "
            f"(got {len(reference)} and {len(supplied)})."
        )
    if list(reference.columns) != list(supplied.columns):
        raise ValueError("Datasets must have identical columns in the same order.")

    reference = reference.reset_index(drop=True)
    supplied = supplied.reset_index(drop=True)
    changes: list[dict[str, object]] = []
    for column in reference.columns:
        left = reference[column]
        right = supplied[column]
        different = left.ne(right) & ~(left.isna() & right.isna())
        for index in different[different].index:
            changes.append(
                {
                    "record_number": int(index) + 1,
                    "column": column,
                    "reference_value": left.iloc[index],
                    "supplied_value": right.iloc[index],
                }
            )
    return pd.DataFrame(
        changes,
        columns=("record_number", "column", "reference_value", "supplied_value"),
    )


def create_visualizations(
    reference: pd.DataFrame,
    supplied: pd.DataFrame,
    output_dir: Path,
) -> list[Path]:
    """Save density and box plots for the three exam scores."""
    figure_dir = output_dir / "figures"
    figure_dir.mkdir(parents=True, exist_ok=True)
    saved_paths: list[Path] = []

    density_figure, density_axes = plt.subplots(1, len(SCORE_COLUMNS), figsize=(15, 4))
    for axis, column in zip(density_axes, SCORE_COLUMNS):
        for frame, label in ((reference, "Reference"), (supplied, "Supplied")):
            values = pd.to_numeric(frame[column], errors="coerce").dropna()
            values.plot(kind="density", ax=axis, label=label)
        axis.set_title(column.title())
        axis.set_xlabel("Score")
        axis.legend()
    density_figure.suptitle("Exam score density: reference vs supplied")
    density_figure.tight_layout()
    density_path = figure_dir / "score_density.png"
    density_figure.savefig(density_path, dpi=150)
    plt.close(density_figure)
    saved_paths.append(density_path)

    box_figure, box_axes = plt.subplots(1, len(SCORE_COLUMNS), figsize=(15, 5))
    for axis, column in zip(box_axes, SCORE_COLUMNS):
        values = [
            pd.to_numeric(frame[column], errors="coerce").dropna()
            for frame in (reference, supplied)
        ]
        axis.boxplot(values, tick_labels=("Reference", "Supplied"))
        axis.set_title(column.title())
        axis.set_ylabel("Score")
    box_figure.suptitle("Exam score box plots: reference vs supplied")
    box_figure.tight_layout()
    box_path = figure_dir / "score_boxplots.png"
    box_figure.savefig(box_path, dpi=150)
    plt.close(box_figure)
    saved_paths.append(box_path)

    return saved_paths


def run_analysis(data_dir: Path, output_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Create quality reports, a row-level comparison, and plots."""
    reference = load_dataset(data_dir / "students_exams.csv")
    supplied = load_dataset(data_dir / "students_exams_error.csv")

    quality_report = pd.DataFrame(
        (
            summarize_dataset(reference, "reference"),
            summarize_dataset(supplied, "supplied"),
        )
    )
    changes = compare_datasets(reference, supplied)

    output_dir.mkdir(parents=True, exist_ok=True)
    quality_report.to_csv(output_dir / "data_quality_report.csv", index=False)
    changes.to_csv(output_dir / "changed_values.csv", index=False)
    create_visualizations(reference, supplied, output_dir)
    return quality_report, changes


def main(argv: Sequence[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=DEFAULT_DATA_DIR)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args(argv)

    report, changes = run_analysis(args.data_dir, args.output_dir)
    print(report.to_string(index=False))
    print(f"\nChanged cells: {len(changes)}")
    print(f"Reports and figures saved to: {args.output_dir.resolve()}")


if __name__ == "__main__":
    main()
