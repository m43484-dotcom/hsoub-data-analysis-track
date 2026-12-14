from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "iris.csv"
OUTPUT_PATH = PROJECT_ROOT / "outputs" / "iris_sepal_relationship.png"
REQUIRED_COLUMNS = {
    "sepal_length",
    "sepal_width",
    "petal_length",
    "petal_width",
    "species",
}


def main() -> None:
    iris = pd.read_csv(DATA_PATH)
    missing_columns = REQUIRED_COLUMNS.difference(iris.columns)
    if missing_columns:
        raise ValueError(f"Dataset is missing required columns: {sorted(missing_columns)}")
    if iris.empty:
        raise ValueError("Dataset contains no rows.")

    print(f"Dataset: {len(iris)} rows, {len(iris.columns)} columns")
    print("\nMean sepal length by species:")
    print(
        iris.groupby("species", observed=True)["sepal_length"]
        .agg(["count", "mean"])
        .round(2)
        .to_string()
    )

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    sns.lineplot(
        data=iris,
        x="sepal_length",
        y="sepal_width",
        hue="species",
    )
    plt.title("Sepal width by sepal length")
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH, dpi=150)
    plt.close()
    print(f"\nPlot saved to: {OUTPUT_PATH.relative_to(PROJECT_ROOT)}")


if __name__ == "__main__":
    main()
