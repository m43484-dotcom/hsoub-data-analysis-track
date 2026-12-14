import unittest
from pathlib import Path

import pandas as pd

from student_marks import load_student_marks, pearson_correlations


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class StudentMarksAnalysisTests(unittest.TestCase):
    def test_loads_original_dataset_and_returns_subject_correlations(self) -> None:
        data = load_student_marks(
            PROJECT_ROOT / "student_marks" / "data" / "stdMarks.csv"
        )

        self.assertEqual(len(data), 10)
        correlations = pearson_correlations(data)
        self.assertEqual(list(correlations.columns), ["Math", "Phy", "Lang"])
        self.assertTrue(correlations.equals(correlations.T))
        self.assertTrue((correlations.values.diagonal() == 1.0).all())

    def test_rejects_missing_required_columns(self) -> None:
        with self.assertRaisesRegex(ValueError, "Math"):
            pearson_correlations(pd.DataFrame({"Phy": [1], "Lang": [2]}))

    def test_rejects_non_numeric_scores(self) -> None:
        data = pd.DataFrame(
            {"Math": ["high"], "Phy": [50], "Lang": [60]}
        )

        with self.assertRaisesRegex(ValueError, "Math"):
            pearson_correlations(data)


if __name__ == "__main__":
    unittest.main()
