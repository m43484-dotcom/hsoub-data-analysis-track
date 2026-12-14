from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = PROJECT_ROOT / "data"
OUTPUT_PATH = PROJECT_ROOT / "outputs" / "happiness_scatterplot.png"
EXPECTED_YEARS = {2015, 2016, 2017, 2018, 2019, 2021, 2022, 2023, 2024, 2025}
REQUIRED_COLUMNS = {
    "Year",
    "Country",
    "Happiness Rank",
    "Happiness Score",
    "Economy (GDP per Capita)",
    "Family",
    "Health (Life Expectancy)",
    "Freedom",
    "Trust (Government Corruption)",
    "Generosity",
    "Data Status",
}
SOURCE_COLUMNS = {
    "Country": ("Country", "Country or region"),
    "Happiness Rank": ("Happiness Rank", "Overall rank", "Happiness.Rank"),
    "Happiness Score": ("Happiness Score", "Score", "Happiness.Score"),
    "Economy (GDP per Capita)": (
        "Economy (GDP per Capita)",
        "Economy..GDP.per.Capita.",
        "GDP per capita",
    ),
    "Family": ("Family", "Social support"),
    "Health (Life Expectancy)": (
        "Health (Life Expectancy)",
        "Health..Life.Expectancy.",
        "Healthy life expectancy",
    ),
    "Freedom": ("Freedom", "Freedom to make life choices"),
    "Trust (Government Corruption)": (
        "Trust (Government Corruption)",
        "Trust..Government.Corruption.",
        "Perceptions of corruption",
    ),
    "Generosity": ("Generosity",),
}


def load_data() -> pd.DataFrame:
    """Load and validate the ten standardized yearly CSV files."""
    paths = sorted(DATA_DIR.glob("*.csv"))
    if len(paths) != len(EXPECTED_YEARS):
        raise ValueError(
            f"Expected {len(EXPECTED_YEARS)} CSV files in {DATA_DIR}, found {len(paths)}."
        )

    frames = []
    for path in paths:
        year = int(path.stem)
        if year not in EXPECTED_YEARS:
            raise ValueError(f"Unexpected data file: {path.name}")
        source = pd.read_csv(path)
        normalized = pd.DataFrame(index=source.index)
        normalized["Year"] = year
        for column, aliases in SOURCE_COLUMNS.items():
            source_column = next((alias for alias in aliases if alias in source.columns), None)
            if source_column is None:
                raise ValueError(
                    f"{path.name} is missing the source column for {column}."
                )
            normalized[column] = source[source_column]
        expected_status = (
            "synthetic example" if year >= 2021 else "source data"
        )
        if year >= 2021:
            if "Data Status" not in source.columns or set(source["Data Status"]) != {
                expected_status
            }:
                raise ValueError(f"{year} data must be marked as synthetic examples.")
        normalized["Data Status"] = expected_status
        frames.append(normalized)

    if {int(path.stem) for path in paths} != EXPECTED_YEARS:
        raise ValueError(f"Expected years {sorted(EXPECTED_YEARS)}.")
    data = pd.concat(frames, ignore_index=True)
    missing_columns = REQUIRED_COLUMNS.difference(data.columns)
    if missing_columns:
        raise ValueError(f"CSV files are missing columns: {sorted(missing_columns)}")

    return data


def create_scatterplot(data: pd.DataFrame, output_path: Path = OUTPUT_PATH) -> Path:
    """Save a scatter plot of GDP per capita against happiness score."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    figure, axis = plt.subplots(figsize=(12, 7))
    sns.scatterplot(
        data=data,
        x="Economy (GDP per Capita)",
        y="Happiness Score",
        hue="Year",
        style="Data Status",
        palette="viridis",
        alpha=0.75,
        ax=axis,
    )
    axis.set_title("GDP per capita and happiness score by year")
    axis.set_xlabel("Economy (GDP per capita)")
    axis.set_ylabel("Happiness score")
    figure.tight_layout()
    figure.savefig(output_path, dpi=160)
    plt.close(figure)
    return output_path


def main() -> None:
    data = load_data()
    output_path = create_scatterplot(data)
    print(f"Loaded {len(data):,} records across {data['Year'].nunique()} years.")
    print("Synthetic example years: 2021–2025.")
    print(f"Scatter plot saved to: {output_path}")


if __name__ == "__main__":
    main()
