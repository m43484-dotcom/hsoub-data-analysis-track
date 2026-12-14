"""Load customer behavior data and create reproducible analysis outputs."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA_PATH = PROJECT_ROOT / "data" / "raw" / "customer_behaviour.csv"
DEFAULT_OUTPUT_PATH = PROJECT_ROOT / "reports"
TARGET_COLUMN = "churn"
ID_COLUMNS = {"user_id", "location_code"}
CATEGORICAL_COLUMNS = ("location_code", "push_status", "credit_card_info_save")


def load_data(data_path: Path) -> pd.DataFrame:
    """Read the semicolon-delimited source and normalize column names."""
    data = pd.read_csv(data_path, sep=";", decimal=",")
    data.columns = (
        data.columns.astype(str)
        .str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )
    if data.empty:
        raise ValueError(f"No records found in {data_path}")
    if TARGET_COLUMN not in data.columns:
        raise ValueError(f"Required target column '{TARGET_COLUMN}' is missing")

    data[TARGET_COLUMN] = pd.to_numeric(data[TARGET_COLUMN], errors="raise")
    if data[TARGET_COLUMN].isna().any():
        raise ValueError(f"'{TARGET_COLUMN}' cannot contain missing values")
    target_values = set(data[TARGET_COLUMN].dropna().unique())
    if not target_values.issubset({0, 1}):
        raise ValueError(f"'{TARGET_COLUMN}' must contain only 0 and 1")
    return data


def summarize_data(data: pd.DataFrame) -> dict[str, int | float]:
    """Return compact dataset quality and target metrics."""
    churn_rate = float(data[TARGET_COLUMN].mean() * 100)
    return {
        "rows": int(len(data)),
        "columns": int(len(data.columns)),
        "missing_values": int(data.isna().sum().sum()),
        "duplicate_rows": int(data.duplicated().sum()),
        "churned_customers": int(data[TARGET_COLUMN].sum()),
        "retained_customers": int((data[TARGET_COLUMN] == 0).sum()),
        "churn_rate_percent": round(churn_rate, 2),
    }


def churn_rates_by_category(data: pd.DataFrame) -> pd.DataFrame:
    """Calculate customer counts and churn rates for available category fields."""
    tables = []
    for column in CATEGORICAL_COLUMNS:
        if column not in data.columns:
            continue
        grouped = (
            data.groupby(column, dropna=False)[TARGET_COLUMN]
            .agg(customers="size", churn_rate="mean")
            .reset_index()
            .rename(columns={column: "category_value"})
        )
        grouped.insert(0, "category", column)
        tables.append(grouped)

    if not tables:
        return pd.DataFrame(
            columns=["category", "category_value", "customers", "churn_rate"]
        )
    return pd.concat(tables, ignore_index=True)


def create_reports(data: pd.DataFrame, output_path: Path) -> None:
    """Write summary tables and figures to the requested output directory."""
    figures_path = output_path / "figures"
    output_path.mkdir(parents=True, exist_ok=True)
    figures_path.mkdir(parents=True, exist_ok=True)

    summary = summarize_data(data)
    (output_path / "dataset_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )

    numeric_columns = [
        column
        for column in data.select_dtypes(include="number").columns
        if column != TARGET_COLUMN and column not in ID_COLUMNS
    ]
    data[numeric_columns].describe().transpose().to_csv(
        output_path / "descriptive_statistics.csv"
    )

    category_rates = churn_rates_by_category(data)
    category_rates.to_csv(output_path / "churn_rate_by_category.csv", index=False)

    columns = 3
    rows = (len(numeric_columns) + columns - 1) // columns
    figure, axes = plt.subplots(rows, columns, figsize=(18, 5 * rows))
    axes = list(axes.flat) if hasattr(axes, "flat") else [axes]
    for axis, column in zip(axes, numeric_columns):
        sns.histplot(data=data, x=column, bins=25, ax=axis, color="steelblue")
        axis.set_title(column.replace("_", " ").title())
    for axis in axes[len(numeric_columns):]:
        axis.remove()
    figure.suptitle("Distribution of numeric behavior measures")
    figure.tight_layout()
    figure.savefig(figures_path / "numeric_distributions.png", dpi=150)
    plt.close(figure)

    figure, axis = plt.subplots(figsize=(7, 5))
    churn_counts = data[TARGET_COLUMN].value_counts().sort_index()
    sns.barplot(
        x=churn_counts.index.astype(str),
        y=churn_counts.values,
        hue=churn_counts.index.astype(str),
        legend=False,
        ax=axis,
        palette=["lightgreen", "lightcoral"][: len(churn_counts)],
    )
    axis.set(title="Customer churn", xlabel="Churn (0 = retained, 1 = churned)")
    axis.set_ylabel("Customers")
    figure.tight_layout()
    figure.savefig(figures_path / "churn_distribution.png", dpi=150)
    plt.close(figure)

    available_categories = [
        column for column in CATEGORICAL_COLUMNS if column in data.columns
    ]
    figure, axes = plt.subplots(
        1, len(available_categories), figsize=(5 * len(available_categories), 5)
    )
    if len(available_categories) == 1:
        axes = [axes]
    for axis, column in zip(axes, available_categories):
        grouped = category_rates[category_rates["category"] == column]
        sns.barplot(
            data=grouped,
            x="category_value",
            y="churn_rate",
            hue="category_value",
            legend=False,
            ax=axis,
            palette="husl",
        )
        axis.set_title(f"Churn rate by {column.replace('_', ' ')}")
        axis.set_xlabel(column.replace("_", " ").title())
        axis.set_ylabel("Churn rate")
        axis.set_ylim(0, 1)
    figure.tight_layout()
    figure.savefig(figures_path / "churn_rate_by_category.png", dpi=150)
    plt.close(figure)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA_PATH)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args()

    data = load_data(args.data)
    create_reports(data, args.output)
    print(f"Analysis complete: {len(data)} records; reports saved to {args.output}")


if __name__ == "__main__":
    main()
