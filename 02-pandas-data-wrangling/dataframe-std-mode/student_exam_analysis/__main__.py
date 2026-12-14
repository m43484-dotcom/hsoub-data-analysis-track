"""Command-line entry point for the student exam analysis."""

import argparse
from pathlib import Path

from .analysis import load_data, write_outputs


def main() -> None:
    parser = argparse.ArgumentParser(description="Analyze student exam score statistics.")
    parser.add_argument(
        "--input",
        type=Path,
        default=Path("data") / "Students_exams.csv",
        help="Path to the student scores CSV file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("reports"),
        help="Directory for generated reports and charts.",
    )
    parser.add_argument(
        "--no-plots",
        action="store_true",
        help="Skip chart generation (matplotlib is still required by the package).",
    )
    args = parser.parse_args()

    data = load_data(args.input)
    results = write_outputs(data, args.output, create_plots=not args.no_plots)
    print(f"Analyzed {results['dataset']['students']} students.")
    print(f"Report files saved to: {args.output.resolve()}")


if __name__ == "__main__":
    main()
