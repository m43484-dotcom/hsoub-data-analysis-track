from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


EXPECTED_COLUMNS = ("Age", "malfunctions", "DaysOff")


def load_data(csv_path: str | Path) -> pd.DataFrame:
    """Load and validate the vehicle malfunction dataset."""
    data = pd.read_csv(csv_path)

    missing_columns = set(EXPECTED_COLUMNS) - set(data.columns)
    if missing_columns:
        raise ValueError(
            f"Dataset is missing required columns: {', '.join(sorted(missing_columns))}"
        )
    if data.empty:
        raise ValueError("Dataset must contain at least one row.")

    data = data.loc[:, list(EXPECTED_COLUMNS)].copy()
    for column in EXPECTED_COLUMNS:
        data[column] = pd.to_numeric(data[column], errors="raise")
    if data.isna().any().any():
        raise ValueError("Dataset contains missing values in required columns.")

    return data


def create_outputs(
    data: pd.DataFrame, output_dir: str | Path
) -> tuple[Path, Path]:
    """Write descriptive statistics and scatter plots to the output directory."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    statistics_path = output_path / "descriptive_statistics.csv"
    chart_path = output_path / "malfunctions_scatter.png"
    data.describe().to_csv(statistics_path)

    figure, axes = plt.subplots(1, 2, figsize=(11, 4.5))
    axes[0].scatter(data["Age"], data["malfunctions"], color="tab:blue")
    axes[0].set(title="Vehicle age vs. malfunctions", xlabel="Age", ylabel="Malfunctions")
    axes[1].scatter(data["Age"], data["DaysOff"], color="tab:orange")
    axes[1].set(title="Vehicle age vs. days off", xlabel="Age", ylabel="Days off")

    for axis in axes:
        axis.grid(True, alpha=0.25)
    figure.tight_layout()
    figure.savefig(chart_path, dpi=150)
    plt.close(figure)

    return statistics_path, chart_path


def main() -> None:
    project_root = Path(__file__).resolve().parents[1]
    data = load_data(project_root / "data" / "car_malfunctions.csv")
    statistics_path, chart_path = create_outputs(data, project_root / "outputs")

    print(f"Loaded {len(data)} records.")
    print(data.describe().round(2).to_string())
    print(f"\nStatistics: {statistics_path}")
    print(f"Chart: {chart_path}")


if __name__ == "__main__":
    main()
