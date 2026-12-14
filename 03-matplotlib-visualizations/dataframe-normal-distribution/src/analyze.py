"""Summarize student marks and save subject density plots."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "Students_Marks.csv"
OUTPUT_PATH = ROOT / "outputs" / "subject_distributions.png"
ID_COLUMN = "Id"


def load_marks(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load marks and validate the expected dataset structure."""
    data = pd.read_csv(path)
    if ID_COLUMN not in data.columns:
        raise ValueError(f"Dataset must contain an {ID_COLUMN!r} column.")

    subjects = data.drop(columns=ID_COLUMN)
    if subjects.empty or subjects.isna().any().any():
        raise ValueError("Dataset must contain complete subject marks.")
    if not all(pd.api.types.is_numeric_dtype(subjects[column]) for column in subjects):
        raise ValueError("All subject marks must be numeric.")
    return subjects


def main() -> None:
    subjects = load_marks()
    print("Descriptive statistics:")
    print(subjects.describe())
    print("\nSkewness:")
    print(subjects.skew())

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    axes = subjects.plot(
        kind="density",
        subplots=True,
        layout=(len(subjects.columns), 1),
        sharex=False,
        figsize=(8, 3 * len(subjects.columns)),
        title="Student marks distribution by subject",
    )
    figure = axes[0, 0].get_figure()
    figure.tight_layout()
    figure.savefig(OUTPUT_PATH, dpi=150)
    plt.close(figure)
    print(f"\nDensity plot saved to: {OUTPUT_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
