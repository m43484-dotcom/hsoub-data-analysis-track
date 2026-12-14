"""Load the supplied datasets and create their visual summaries."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd


AGE_DATA_FILE = "car_malfunctions.csv"
MANUFACTURER_DATA_FILE = "car_malfunctions_2.csv"


def _read_dataset(path: Path, required_columns: tuple[str, ...]) -> pd.DataFrame:
    if not path.is_file():
        raise FileNotFoundError(f"Dataset not found: {path}")

    frame = pd.read_csv(path)
    missing_columns = [column for column in required_columns if column not in frame.columns]
    if missing_columns:
        raise ValueError(f"{path.name} is missing required columns: {', '.join(missing_columns)}")
    if frame.empty:
        raise ValueError(f"Dataset is empty: {path}")
    if frame[list(required_columns)].isna().any().any():
        raise ValueError(f"{path.name} contains missing values in required columns")
    return frame


def load_datasets(data_dir: Path) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Return the age-based and manufacturer-based datasets."""
    data_dir = Path(data_dir)
    age_data = _read_dataset(
        data_dir / AGE_DATA_FILE,
        ("Age", "malfunctions", "DaysOff"),
    )
    manufacturer_data = _read_dataset(
        data_dir / MANUFACTURER_DATA_FILE,
        ("Name", "Malfunctions"),
    )
    return age_data, manufacturer_data


def create_figures(data_dir: Path, output_dir: Path) -> tuple[Path, Path]:
    """Create line and horizontal bar charts and return their file paths."""
    age_data, manufacturer_data = load_datasets(data_dir)
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    line_path = output_dir / "age_malfunctions.png"
    figure, axes = plt.subplots(2, 1, figsize=(9, 8), sharex=True)
    axes[0].plot(age_data["Age"], age_data["malfunctions"], marker="o", color="#1769aa")
    axes[0].set_title("Malfunctions by vehicle age")
    axes[0].set_ylabel("Malfunctions")
    axes[0].grid(True, alpha=0.3)
    axes[1].plot(age_data["Age"], age_data["DaysOff"], marker="o", color="#e07a2d")
    axes[1].set_title("Days off by vehicle age")
    axes[1].set_xlabel("Age (years)")
    axes[1].set_ylabel("Days off")
    axes[1].grid(True, alpha=0.3)
    figure.tight_layout()
    figure.savefig(line_path, dpi=150)
    plt.close(figure)

    bar_path = output_dir / "manufacturer_malfunctions.png"
    ranked_data = manufacturer_data.sort_values("Malfunctions")
    figure, axis = plt.subplots(figsize=(9, 5))
    axis.barh(ranked_data["Name"], ranked_data["Malfunctions"], color="#4caf50")
    axis.set_title("Malfunctions by manufacturer")
    axis.set_xlabel("Malfunctions")
    axis.set_ylabel("Manufacturer")
    axis.grid(axis="x", alpha=0.3)
    figure.tight_layout()
    figure.savefig(bar_path, dpi=150)
    plt.close(figure)

    return line_path, bar_path
