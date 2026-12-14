"""Summarize car malfunction data and create a subplot dashboard."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_COLUMNS = ("Age", "malfunctions", "DaysOff")


def load_data(data_path: Path) -> pd.DataFrame:
    """Load the CSV and validate the columns used by this project."""
    if not data_path.is_file():
        raise FileNotFoundError(f"Dataset not found: {data_path}")

    frame = pd.read_csv(data_path)
    missing_columns = [column for column in DATA_COLUMNS if column not in frame.columns]
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing_columns)}")
    if frame.empty:
        raise ValueError("Dataset contains no records.")
    if frame[list(DATA_COLUMNS)].isna().any().any():
        raise ValueError("Required data columns must not contain missing values.")

    for column in DATA_COLUMNS:
        frame[column] = pd.to_numeric(frame[column], errors="raise")

    return frame


def create_outputs(frame: pd.DataFrame, output_dir: Path) -> tuple[Path, Path]:
    """Write descriptive statistics and a four-panel chart."""
    figures_dir = output_dir / "figures"
    reports_dir = output_dir / "reports"
    figures_dir.mkdir(parents=True, exist_ok=True)
    reports_dir.mkdir(parents=True, exist_ok=True)

    summary_path = reports_dir / "data_summary.csv"
    summary = frame[list(DATA_COLUMNS)].agg(["count", "mean", "median", "min", "max"]).T
    summary.to_csv(summary_path, float_format="%.2f")

    figure_path = figures_dir / "car_malfunctions_dashboard.png"
    figure, axes = plt.subplots(2, 2, figsize=(12, 8))
    plots = (
        ("Age", "malfunctions", "Age vs. Malfunctions"),
        ("Age", "DaysOff", "Age vs. Days Off"),
        ("malfunctions", "DaysOff", "Malfunctions vs. Days Off"),
    )

    for axis, (x_column, y_column, title) in zip(axes.flat, plots):
        axis.plot(frame[x_column], frame[y_column], marker="o")
        axis.set(title=title, xlabel=x_column, ylabel=y_column)
        axis.grid(True, alpha=0.3)

    axes[1, 1].axis("off")
    axes[1, 1].text(
        0.05,
        0.9,
        "\n".join(
            (
                "Dataset overview",
                f"Records: {len(frame)}",
                f"Age range: {frame['Age'].min():g}–{frame['Age'].max():g}",
                f"Mean malfunctions: {frame['malfunctions'].mean():.2f}",
                f"Mean days off: {frame['DaysOff'].mean():.2f}",
            )
        ),
        va="top",
        fontsize=12,
        linespacing=1.8,
    )

    figure.suptitle("Car Malfunctions — Data Overview", fontsize=15)
    figure.tight_layout()
    figure.savefig(figure_path, dpi=150, bbox_inches="tight")
    plt.close(figure)

    return summary_path, figure_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze car malfunction data.")
    parser.add_argument(
        "--data",
        type=Path,
        default=PROJECT_ROOT / "data" / "car_malfunctions.csv",
        help="Path to the input CSV (default: data/car_malfunctions.csv).",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "outputs",
        help="Directory for generated reports and figures (default: outputs).",
    )
    args = parser.parse_args()

    frame = load_data(args.data)
    summary_path, figure_path = create_outputs(frame, args.output_dir)

    print(f"Analyzed {len(frame)} records from {args.data}")
    print(f"Summary: {summary_path}")
    print(f"Dashboard: {figure_path}")


if __name__ == "__main__":
    main()
