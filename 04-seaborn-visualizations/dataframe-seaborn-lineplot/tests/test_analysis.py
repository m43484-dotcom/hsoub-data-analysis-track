from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.analyze_euro_rates import load_euro_rates, prepare_lineplot_data


def test_load_euro_rates():
    rates = load_euro_rates()
    assert rates.shape == (6229, 4)
    assert list(rates.columns) == [
        "Date",
        "Australian dollar",
        "Canadian dollar",
        "US dollar",
    ]
    assert str(rates["Date"].dtype) == "datetime64[us]"
    assert rates["Date"].min() == pd.Timestamp("1999-01-04")


def test_prepare_lineplot_data():
    lineplot_data = prepare_lineplot_data(load_euro_rates())
    assert lineplot_data.shape == (123, 3)
    assert lineplot_data["Currency"].nunique() == 3
    assert lineplot_data["Date"].min() == pd.Timestamp("2022-12-01")
