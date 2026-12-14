import json
from pathlib import Path

import matplotlib.pyplot as plt


DATA_FILE = Path(__file__).resolve().parents[2] / "data" / "matplotlib_data.json"


def load_data() -> tuple[list[int], list[int]]:
    with DATA_FILE.open(encoding="utf-8") as file:
        data = json.load(file)

    x_values = data["x_values_final"]
    y_values = data["y_values"]
    if len(x_values) != len(y_values):
        raise ValueError("The X and Y data must contain the same number of values.")
    return x_values, y_values


def main() -> None:
    x_values, y_values = load_data()
    plt.plot(x_values, y_values, linewidth=3)
    plt.title("Random Numbers", fontsize=24)
    plt.xlabel("X axes", fontsize=14)
    plt.ylabel("Y axes", fontsize=14)
    plt.show()


if __name__ == "__main__":
    main()
