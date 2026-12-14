"""Command-line entry point for the analysis."""

import argparse
from pathlib import Path

import matplotlib.pyplot as plt

from correlation_analysis.analysis import calculate_correlations, load_marks
from correlation_analysis.plotting import create_correlation_plot


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Calculate and plot correlations between student marks."
    )
    project_root = Path(__file__).resolve().parents[2]
    parser.add_argument(
        "--data",
        type=Path,
        default=project_root / "data" / "stdMarks.csv",
        help="Path to the marks CSV file.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        help="Save the heatmap to this image path instead of opening a window.",
    )
    args = parser.parse_args()

    correlations = calculate_correlations(load_marks(args.data))
    print("Pearson correlation matrix:")
    print(correlations.round(6).to_string())

    figure = create_correlation_plot(correlations)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        figure.savefig(args.output, dpi=150, bbox_inches="tight")
        plt.close(figure)
        print(f"\nHeatmap saved to: {args.output}")
    else:
        plt.show()


if __name__ == "__main__":
    main()
