import argparse
import csv
from pathlib import Path

import matplotlib.pyplot as plt


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATA = PROJECT_ROOT / "data" / "fruit_data.csv"
DEFAULT_OUTPUT = PROJECT_ROOT / "output" / "fruit_distribution.png"
COLORS = ["gold", "hotpink", "blue", "#4CAF50"]
EXPLODE = [0.2, 0.1, 0, 0]


def load_data(csv_path):
    with csv_path.open(encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        if reader.fieldnames != ["fruit", "value"]:
            raise ValueError("CSV must contain exactly these columns: fruit,value")

        rows = list(reader)

    if not rows:
        raise ValueError("CSV must contain at least one fruit row")

    labels = [row["fruit"].strip() for row in rows]
    try:
        values = [float(row["value"]) for row in rows]
    except (TypeError, ValueError) as error:
        raise ValueError("Every fruit value must be a number") from error

    if any(not label for label in labels):
        raise ValueError("Fruit names cannot be empty")
    if any(value <= 0 for value in values):
        raise ValueError("Fruit values must be greater than zero")

    return labels, values


def create_chart(labels, values, output_path, show=False):
    output_path.parent.mkdir(parents=True, exist_ok=True)

    colors = [COLORS[index % len(COLORS)] for index in range(len(labels))]
    explode = [EXPLODE[index] if index < len(EXPLODE) else 0 for index in range(len(labels))]

    figure, axis = plt.subplots()
    axis.pie(
        values,
        labels=labels,
        colors=colors,
        explode=explode,
        shadow=True,
        autopct="%1.1f%%",
        startangle=90,
    )
    axis.axis("equal")
    figure.savefig(output_path, bbox_inches="tight")

    if show:
        plt.show()

    plt.close(figure)


def main():
    parser = argparse.ArgumentParser(description="Create a pie chart from fruit data.")
    parser.add_argument("--input", type=Path, default=DEFAULT_DATA, help="Path to the input CSV")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Path for the chart image")
    parser.add_argument("--show", action="store_true", help="Display the chart after saving it")
    args = parser.parse_args()

    labels, values = load_data(args.input)
    create_chart(labels, values, args.output, show=args.show)
    print(f"Chart saved to: {args.output.resolve()}")


if __name__ == "__main__":
    main()
