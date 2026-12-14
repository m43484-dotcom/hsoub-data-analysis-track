import unittest

import pandas as pd

from src.exam_analysis import compare_datasets, summarize_dataset


class ExamAnalysisTests(unittest.TestCase):
    def test_summary_counts_missing_and_invalid_score_cells(self) -> None:
        frame = pd.DataFrame(
            {
                "gender": ["female", "male"],
                "math score": [80, 110],
                "reading score": [None, 70],
                "writing score": [60, "unknown"],
            }
        )

        summary = summarize_dataset(frame, "sample")

        self.assertEqual(summary["missing_cells"], 1)
        self.assertEqual(summary["invalid_score_cells"], 2)

    def test_comparison_includes_changed_and_missing_values(self) -> None:
        reference = pd.DataFrame(
            {
                "gender": ["female", "male"],
                "math score": [80, 70],
                "reading score": [90, 75],
                "writing score": [85, 72],
            }
        )
        supplied = reference.copy()
        supplied.loc[0, "math score"] = 20
        supplied.loc[1, "writing score"] = None

        changes = compare_datasets(reference, supplied)

        self.assertEqual(changes["record_number"].tolist(), [1, 2])
        self.assertEqual(changes["column"].tolist(), ["math score", "writing score"])

    def test_comparison_rejects_different_row_counts(self) -> None:
        reference = pd.DataFrame({"gender": ["female"]})
        supplied = pd.DataFrame({"gender": ["female", "male"]})

        with self.assertRaisesRegex(ValueError, "same number of rows"):
            compare_datasets(reference, supplied)


if __name__ == "__main__":
    unittest.main()
