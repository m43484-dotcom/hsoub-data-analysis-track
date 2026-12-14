"""Command-line entry point for the student exam statistics project."""

import argparse
from pathlib import Path
from typing import Sequence

from student_exams.statistics import analyze_dataset, load_dataset

DEFAULT_DATASET = Path(__file__).resolve().parents[2] / "data" / "students_exams.csv"


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Summarize student mathematics, reading, and writing scores."
    )
    parser.add_argument(
        "csv_path",
        nargs="?",
        type=Path,
        default=DEFAULT_DATASET,
        help=f"CSV file to analyze (default: {DEFAULT_DATASET})",
    )
    args = parser.parse_args(argv)

    dataset = load_dataset(args.csv_path)
    summaries = analyze_dataset(dataset)
    print(f"Student records: {len(dataset)}")
    print(
        f"{'Subject':<16} {'Count':>7} {'Mean':>9} {'Median':>9} "
        f"{'Min':>7} {'Max':>7} {'Q25':>9} {'Q75':>9}"
    )
    for subject, stats in summaries.items():
        print(
            f"{subject:<16} {stats['count']:>7} {stats['mean']:>9.2f} "
            f"{stats['median']:>9.2f} {stats['min']:>7.2f} "
            f"{stats['max']:>7.2f} {stats['q25']:>9.2f} {stats['q75']:>9.2f}"
        )
    return 0
