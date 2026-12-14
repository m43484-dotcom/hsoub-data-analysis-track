"""Create bar plots from the bundled Titanic dataset."""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.ticker import PercentFormatter


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "titanic.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"
CLASS_ORDER = ["Third", "Second", "First"]
PORT_ORDER = ["Southampton", "Cherbourg", "Queenstown"]


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the Titanic CSV and check columns used by the plots."""
    if not path.is_file():
        raise FileNotFoundError(f"Titanic data file not found: {path}")

    data = pd.read_csv(path)
    required_columns = {"survived", "sex", "class", "embark_town"}
    missing_columns = required_columns.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Titanic data is missing required columns: {missing}")
    return data


def create_plots(data: pd.DataFrame, output_dir: Path = OUTPUT_DIR) -> list[Path]:
    """Save survival-rate plots by sex and by passenger class/embarkation town."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid", context="notebook")
    saved_paths = []

    fig, ax = plt.subplots(figsize=(7, 5))
    sns.barplot(
        data=data,
        x="sex",
        y="survived",
        hue="sex",
        palette={"female": "#e76f51", "male": "#457b9d"},
        dodge=False,
        legend=False,
        ax=ax,
    )
    ax.set(
        title="Titanic Survival Rate by Sex",
        xlabel="Sex",
        ylabel="Survival rate",
        ylim=(0, 1),
    )
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    fig.tight_layout()
    sex_path = output_dir / "survival_by_sex.png"
    fig.savefig(sex_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    saved_paths.append(sex_path)

    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(
        data=data,
        x="class",
        y="survived",
        hue="embark_town",
        order=CLASS_ORDER,
        hue_order=PORT_ORDER,
        palette="Set2",
        ax=ax,
    )
    ax.set(
        title="Titanic Survival Rate by Passenger Class and Embarkation Town",
        xlabel="Passenger class",
        ylabel="Survival rate",
        ylim=(0, 1),
    )
    ax.yaxis.set_major_formatter(PercentFormatter(1))
    ax.legend(title="Embarkation town")
    fig.tight_layout()
    class_path = output_dir / "survival_by_class_and_town.png"
    fig.savefig(class_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
    saved_paths.append(class_path)

    return saved_paths


def main() -> None:
    data = load_data()
    saved_paths = create_plots(data)
    print(f"Loaded {len(data)} Titanic passenger records.")
    for path in saved_paths:
        print(f"Saved plot: {path}")


if __name__ == "__main__":
    main()
