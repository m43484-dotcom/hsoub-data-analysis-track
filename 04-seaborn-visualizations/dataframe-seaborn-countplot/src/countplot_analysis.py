from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "tips.csv"
OUTPUT_DIR = PROJECT_ROOT / "outputs" / "figures"
REQUIRED_COLUMNS = {
    "total_bill",
    "tip",
    "sex",
    "smoker",
    "day",
    "time",
    "size",
}


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    data = pd.read_csv(path)
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        missing = ", ".join(sorted(missing_columns))
        raise ValueError(f"Dataset is missing required columns: {missing}")
    if data.empty:
        raise ValueError("Dataset contains no rows.")
    return data


def save_countplot(
    data: pd.DataFrame,
    filename: str,
    title: str,
    *,
    x: str | None = None,
    y: str | None = None,
    hue: str | None = None,
    order: list[str] | None = None,
    palette: str | None = None,
    legend: bool | str = "auto",
    show_labels: bool = False,
) -> Path:
    figure, axis = plt.subplots(figsize=(8, 5))
    sns.countplot(
        data=data,
        x=x,
        y=y,
        hue=hue,
        order=order,
        palette=palette,
        legend=legend,
        ax=axis,
    )
    axis.set_title(title)
    axis.set_xlabel(x.replace("_", " ").title() if x else "")
    axis.set_ylabel(y.replace("_", " ").title() if y else "Count")

    if show_labels:
        for container in axis.containers:
            axis.bar_label(container)

    figure.tight_layout()
    output_path = OUTPUT_DIR / filename
    figure.savefig(output_path, dpi=150, bbox_inches="tight")
    plt.close(figure)
    return output_path


def create_plots(data: pd.DataFrame) -> list[Path]:
    day_frequency_order = data["day"].value_counts().index.tolist()
    day_ascending_order = data["day"].value_counts(ascending=True).index.tolist()

    return [
        save_countplot(
            data, "sex_count.png", "Customer count by sex", x="sex"
        ),
        save_countplot(
            data,
            "sex_count_ordered.png",
            "Customer count by sex (ordered)",
            x="sex",
            order=["Female", "Male"],
        ),
        save_countplot(
            data, "day_count.png", "Customer count by day", x="day"
        ),
        save_countplot(
            data,
            "day_count_custom_order.png",
            "Customer count by day (custom order)",
            x="day",
            order=["Sat", "Sun", "Thur", "Fri"],
        ),
        save_countplot(
            data,
            "day_count_descending.png",
            "Customer count by day (most to fewest)",
            x="day",
            order=day_frequency_order,
        ),
        save_countplot(
            data,
            "day_count_ascending.png",
            "Customer count by day (fewest to most)",
            x="day",
            order=day_ascending_order,
        ),
        save_countplot(
            data,
            "sex_by_smoker.png",
            "Customer count by sex and smoker status",
            x="sex",
            hue="smoker",
            show_labels=True,
        ),
        save_countplot(
            data,
            "sex_by_smoker_horizontal.png",
            "Customer count by sex and smoker status",
            y="sex",
            hue="smoker",
        ),
        save_countplot(
            data,
            "sex_count_set2.png",
            "Customer count by sex (Set2 palette)",
            x="sex",
            hue="sex",
            order=["Female", "Male"],
            palette="Set2",
            legend=False,
        ),
    ]


def main() -> None:
    sns.set_theme(style="whitegrid")
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()
    plot_paths = create_plots(data)

    print(f"Loaded {len(data)} rows and {len(data.columns)} columns from {DATA_PATH}")
    print(f"Saved {len(plot_paths)} plots to {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
