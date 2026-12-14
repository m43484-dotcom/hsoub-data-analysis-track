"""Command-line entry point for the student score analysis."""

import argparse
from pathlib import Path

from student_stats.analysis import load_data, summarize_scores

PROJECT_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA = PROJECT_ROOT / "data" / "Students_exams.csv"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Summarize math, reading, and writing exam scores."
    )
    parser.add_argument(
        "--input",
        type=Path,
        default=DEFAULT_DATA,
        help="Path to the student scores CSV.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Optional path for saving the summary as a CSV file.",
    )
    args = parser.parse_args()

    data = load_data(args.input)
    summary = summarize_scores(data)
    print(f"Loaded {len(data)} student records from {args.input}")
    print(summary.to_string(float_format=lambda value: f"{value:.2f}"))

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        summary.to_csv(args.output, index_label="Statistic")
        print(f"\nSummary saved to {args.output}")


if __name__ == "__main__":
    main()
