"""Focused tests for student exam data validation and statistics."""

import unittest

import pandas as pd

from student_exam_analysis import analyze_data, validate_data


class AnalysisTests(unittest.TestCase):
    def setUp(self) -> None:
        self.data = pd.DataFrame(
            {
                "gender": ["female", "male", "female"],
                "math score": [50, 60, 70],
                "reading score": [60, 70, 80],
                "writing score": [70, 80, 90],
            }
        )

    def test_analysis_reports_sample_standard_deviation_and_modes(self) -> None:
        report = analyze_data(self.data)

        self.assertEqual(report["dataset"]["students"], 3)
        self.assertEqual(report["subject_statistics"]["math score"]["standard_deviation"], 10.0)
        self.assertEqual(report["subject_statistics"]["math score"]["mode"], [50, 60, 70])
        self.assertEqual(report["dataset"]["missing_values"], 0)

    def test_validation_rejects_scores_outside_exam_range(self) -> None:
        self.data.loc[0, "math score"] = 101

        with self.assertRaisesRegex(ValueError, "between 0 and 100"):
            validate_data(self.data)

    def test_validation_reports_missing_required_columns(self) -> None:
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            validate_data(self.data.drop(columns=["writing score"]))


if __name__ == "__main__":
    unittest.main()
