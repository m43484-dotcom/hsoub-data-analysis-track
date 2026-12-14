from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "tips.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    data = pd.read_csv(path)
    required = {"day", "size", "tip", "total_bill"}
    missing = required.difference(data.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")
    if data[list(required)].isna().any().any():
        raise ValueError("Required columns contain missing values")
    return data


def create_boxplots(data: pd.DataFrame) -> list[Path]:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    saved: list[Path] = []

    sns.set_theme(style="whitegrid")

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.boxplot(data=data, x="day", y="total_bill", hue="day", legend=False, ax=ax)
    ax.set_title("Total Bill Distribution by Day")
    ax.set_xlabel("Day")
    ax.set_ylabel("Total Bill")
    fig.tight_layout()
    pandas_path = OUTPUT_DIR / "total_bill_by_day.png"
    fig.savefig(pandas_path, dpi=150)
    plt.close(fig)
    saved.append(pandas_path)

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.boxplot(data=data, x="size", y="tip", hue="size", legend=False, ax=ax)
    ax.set_title("Tip Distribution by Party Size")
    ax.set_xlabel("Party Size")
    ax.set_ylabel("Tip")
    fig.tight_layout()
    seaborn_path = OUTPUT_DIR / "tip_by_size.png"
    fig.savefig(seaborn_path, dpi=150)
    plt.close(fig)
    saved.append(seaborn_path)

    fig, ax = plt.subplots(figsize=(9, 6))
    sns.boxplot(data=data, x="day", y="total_bill", hue="smoker", ax=ax)
    ax.set_title("Total Bill by Day and Smoking Status")
    ax.set_xlabel("Day")
    ax.set_ylabel("Total Bill")
    ax.legend(title="Smoker")
    fig.tight_layout()
    comparison_path = OUTPUT_DIR / "total_bill_by_day_and_smoker.png"
    fig.savefig(comparison_path, dpi=150)
    plt.close(fig)
    saved.append(comparison_path)

    return saved


def print_summary(data: pd.DataFrame) -> None:
    print(f"Rows: {len(data)}")
    print(f"Columns: {len(data.columns)}")
    print("\nTotal bill summary:")
    print(data["total_bill"].describe().round(2).to_string())
    print("\nMedian tip by party size:")
    print(data.groupby("size", observed=True)["tip"].median().round(2).to_string())


def main() -> None:
    data = load_data()
    print_summary(data)
    for path in create_boxplots(data):
        print(f"Saved: {path}")


if __name__ == "__main__":
    main()
