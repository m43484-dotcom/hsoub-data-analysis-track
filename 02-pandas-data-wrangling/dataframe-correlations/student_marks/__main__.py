"""Command-line entry point for the student marks analysis."""

import argparse
from pathlib import Path

from .analysis import DEFAULT_DATA_PATH, load_student_marks, pearson_correlations


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze correlations between student marks.")
    parser.add_argument(
        "--data",
        type=Path,
        default=DEFAULT_DATA_PATH,
        help="Path to the student marks CSV file.",
    )
    args = parser.parse_args()

    data = load_student_marks(args.data)
    print(f"Loaded {len(data)} student records.")
    print("\nFirst five records:")
    print(data.head().to_string(index=False))
    print("\nPearson correlation matrix:")
    print(pearson_correlations(data).to_string(float_format=lambda value: f"{value:.3f}"))


if __name__ == "__main__":
    main()
