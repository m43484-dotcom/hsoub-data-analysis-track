"""Plot a student marks correlation matrix."""

import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import pandas as pd


def create_correlation_plot(correlations: pd.DataFrame) -> Figure:
    """Build a labeled heatmap from a correlation matrix."""
    labels = correlations.columns.tolist()
    figure, axis = plt.subplots()
    image = axis.imshow(correlations, cmap="coolwarm", vmin=-1, vmax=1)
    figure.colorbar(image, ax=axis, label="Pearson correlation")
    axis.set_xticks(range(len(labels)), labels=labels)
    axis.set_yticks(range(len(labels)), labels=labels)
    axis.set_title("Correlation between student marks")

    for row in range(len(labels)):
        for column in range(len(labels)):
            axis.text(
                column,
                row,
                f"{correlations.iloc[row, column]:.2f}",
                ha="center",
                va="center",
            )

    figure.tight_layout()
    return figure
