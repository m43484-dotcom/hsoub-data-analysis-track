"""Tests for student marks correlation analysis."""

from pathlib import Path
import unittest

import pandas as pd

from correlation_analysis.analysis import (
    MARK_COLUMNS,
    calculate_correlations,
    load_marks,
)

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class AnalysisTests(unittest.TestCase):
    def test_loads_extracted_dataset_and_calculates_expected_correlations(self) -> None:
        data = load_marks(PROJECT_ROOT / "data" / "stdMarks.csv")

        self.assertEqual(len(data), 10)
        self.assertEqual(tuple(data.columns), ("Id", "Math", "Phy", "Lang", "Pass"))

        correlations = calculate_correlations(data)
        self.assertEqual(tuple(correlations.columns), MARK_COLUMNS)
        self.assertAlmostEqual(correlations.loc["Math", "Phy"], 0.970892, places=6)
        self.assertLess(correlations.loc["Math", "Lang"], 0)
        self.assertTrue((correlations.values.diagonal() == 1).all())

    def test_missing_mark_columns_raise_a_clear_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "Phy, Lang"):
            calculate_correlations(pd.DataFrame({"Math": [10, 20]}))


if __name__ == "__main__":
    unittest.main()
