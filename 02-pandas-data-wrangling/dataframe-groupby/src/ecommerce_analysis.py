"""Reusable analysis and reporting for the ecommerce sample dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]
REQUIRED_COLUMNS = {"Id", "Gender", "Country", "Amount"}


def validate_transactions(data: pd.DataFrame) -> pd.DataFrame:
    """Validate the transaction schema and return a normalized copy."""
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        raise ValueError(
            "Missing required columns: " + ", ".join(sorted(missing_columns))
        )

    transactions = data.loc[:, ["Id", "Gender", "Country", "Amount"]].copy()
    if transactions.isna().any().any():
        missing_values = transactions.columns[transactions.isna().any()].tolist()
        raise ValueError("Missing values found in: " + ", ".join(missing_values))

    if transactions["Id"].duplicated().any():
        raise ValueError("Id values must be unique.")

    for column in ("Gender", "Country"):
        empty_values = transactions[column].astype("string").str.strip().eq("")
        if empty_values.any():
            raise ValueError(f"{column} values must not be empty.")

    try:
        transactions["Amount"] = pd.to_numeric(
            transactions["Amount"], errors="raise"
        )
    except (TypeError, ValueError) as error:
        raise ValueError("Amount values must be numeric.") from error

    if (transactions["Amount"] < 0).any():
        raise ValueError("Amount values must not be negative.")

    return transactions


def load_transactions(csv_path: Path) -> pd.DataFrame:
    """Load and validate transactions from a CSV file."""
    return validate_transactions(pd.read_csv(csv_path))


def summarize_by_country(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize transaction count and amount by country."""
    transactions = validate_transactions(data)
    return (
        transactions.groupby("Country", as_index=False)
        .agg(
            transactions=("Id", "count"),
            total_amount=("Amount", "sum"),
            average_amount=("Amount", "mean"),
        )
        .sort_values("total_amount", ascending=False, ignore_index=True)
    )


def summarize_by_country_and_gender(data: pd.DataFrame) -> pd.DataFrame:
    """Summarize transaction count and amount by country and gender."""
    transactions = validate_transactions(data)
    return (
        transactions.groupby(["Country", "Gender"], as_index=False)
        .agg(
            transactions=("Id", "count"),
            total_amount=("Amount", "sum"),
            average_amount=("Amount", "mean"),
        )
        .sort_values(
            ["Country", "Gender"], ascending=[True, True], ignore_index=True
        )
    )


def save_country_chart(summary: pd.DataFrame, output_path: Path) -> None:
    """Save a bar chart comparing total transaction amounts by country."""
    figure, axis = plt.subplots(figsize=(8, 5))
    bars = axis.bar(summary["Country"], summary["total_amount"], color="#2f6f8f")
    axis.bar_label(bars, fmt="%.0f", padding=4)
    axis.set_title("Total transaction amount by country")
    axis.set_xlabel("Country")
    axis.set_ylabel("Amount (unit not specified)")
    axis.spines[["top", "right"]].set_visible(False)
    figure.tight_layout()
    figure.savefig(output_path, dpi=160, bbox_inches="tight")
    plt.close(figure)


def run_analysis(data_path: Path, output_dir: Path) -> None:
    """Create summary CSV files and a chart from the source dataset."""
    data = load_transactions(data_path)
    country_summary = summarize_by_country(data)
    segment_summary = summarize_by_country_and_gender(data)

    output_dir.mkdir(parents=True, exist_ok=True)
    country_summary.to_csv(output_dir / "country_summary.csv", index=False)
    segment_summary.to_csv(output_dir / "country_gender_summary.csv", index=False)
    save_country_chart(country_summary, output_dir / "amount_by_country.png")

    print(f"Loaded {len(data)} transactions from {data_path}")
    print("\nSummary by country:")
    print(
        country_summary.to_string(
            index=False, float_format=lambda value: f"{value:.2f}"
        )
    )
    print(f"\nReports saved to {output_dir}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze ecommerce transactions by country and gender."
    )
    parser.add_argument(
        "--data",
        type=Path,
        default=PROJECT_ROOT / "data" / "Ecommerce.csv",
        help="Path to the source CSV file.",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=PROJECT_ROOT / "reports",
        help="Directory where generated reports will be saved.",
    )
    arguments = parser.parse_args()
    run_analysis(arguments.data, arguments.output_dir)


if __name__ == "__main__":
    main()
