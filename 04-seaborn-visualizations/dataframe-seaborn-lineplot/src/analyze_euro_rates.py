from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = PROJECT_ROOT / "data" / "raw" / "euro-daily-hist_1999_2022.csv"
DEFAULT_OUTPUT = PROJECT_ROOT / "outputs"


def load_euro_rates(csv_path: Path = DEFAULT_DATA) -> pd.DataFrame:
    rates = pd.read_csv(csv_path)
    rates = rates.iloc[:, [0, 1, 4, -2]].copy()
    rates.columns = ["Date", "Australian dollar", "Canadian dollar", "US dollar"]

    rates["Date"] = pd.to_datetime(rates["Date"], format="%Y-%m-%d")
    for currency in ["Australian dollar", "Canadian dollar", "US dollar"]:
        rates[currency] = pd.to_numeric(rates[currency], errors="coerce")

    return rates


def prepare_lineplot_data(rates: pd.DataFrame, start_date: str = "2022-12-01") -> pd.DataFrame:
    currencies = ["Australian dollar", "Canadian dollar", "US dollar"]
    long_rates = pd.melt(
        rates,
        id_vars="Date",
        value_vars=currencies,
        value_name="Euro rate",
        var_name="Currency",
    )
    long_rates = long_rates.loc[
        long_rates["Date"] >= pd.Timestamp(start_date)
    ].sort_values(["Date", "Currency"], ignore_index=True)
    return long_rates


def plot_usd(rates: pd.DataFrame, output_dir: Path = DEFAULT_OUTPUT) -> Path:
    usd = rates.loc[rates["Currency"] == "US dollar"]
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(20, 5))
    sns.lineplot(
        data=usd,
        x="Date",
        y="Euro rate",
        marker="*",
        markerfacecolor="limegreen",
        markersize=12,
        ax=ax,
    )
    ax.set(
        title="Euro-USD exchange rate",
        xlabel="Date",
        ylabel="Euro rate",
    )
    fig.tight_layout()
    output_path = output_dir / "euro_usd_lineplot.png"
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path


def plot_currency_comparison(rates: pd.DataFrame, output_dir: Path = DEFAULT_OUTPUT) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)

    fig, ax = plt.subplots(figsize=(20, 5))
    sns.lineplot(
        data=rates,
        x="Date",
        y="Euro rate",
        hue="Currency",
        palette=["magenta", "deepskyblue", "yellowgreen"],
        ax=ax,
    )
    ax.set(
        title="Euro rates for Australian, Canadian, and US dollars",
        xlabel="Date",
        ylabel="Euro rate",
    )
    fig.tight_layout()
    output_path = output_dir / "currency_comparison.png"
    fig.savefig(output_path, dpi=150)
    plt.close(fig)
    return output_path


def main() -> None:
    rates = load_euro_rates()
    lineplot_data = prepare_lineplot_data(rates)
    usd_output = plot_usd(lineplot_data)
    comparison_output = plot_currency_comparison(lineplot_data)
    print(f"Prepared {len(lineplot_data)} observations.")
    print(f"Saved: {usd_output}")
    print(f"Saved: {comparison_output}")


if __name__ == "__main__":
    main()
