import unittest
from pathlib import Path

import pandas as pd

from src.analyze import read_dataset, summarize_frame

PROJECT_ROOT = Path(__file__).resolve().parents[1]


class SummarizeFrameTests(unittest.TestCase):
    def test_reports_missing_non_numeric_and_out_of_range_scores(self) -> None:
        frame = pd.DataFrame(
            {
                "gender": ["female", "male", "female"],
                "math score": [10, 101, 50],
                "reading score": [20, None, "invalid"],
                "writing score": [30, 40, -1],
            }
        )

        summary = summarize_frame(frame)

        self.assertEqual(summary["rows"], 3)
        self.assertEqual(summary["scores"]["math score"]["out_of_range"], 1)
        self.assertEqual(summary["scores"]["reading score"]["missing"], 1)
        self.assertEqual(summary["scores"]["reading score"]["non_numeric"], 1)
        self.assertEqual(summary["scores"]["writing score"]["out_of_range"], 1)

    def test_supplied_datasets_have_expected_quality_counts(self) -> None:
        data_dir = PROJECT_ROOT / "data" / "raw"
        original = summarize_frame(read_dataset(data_dir / "Students_exams.csv"))
        with_errors = summarize_frame(
            read_dataset(data_dir / "Students_exams_error.csv")
        )

        self.assertEqual(original["rows"], 1000)
        self.assertEqual(
            sum(score["out_of_range"] for score in original["scores"].values()), 0
        )
        self.assertEqual(with_errors["scores"]["reading score"]["out_of_range"], 14)
        self.assertEqual(with_errors["scores"]["writing score"]["out_of_range"], 3)
        self.assertEqual(with_errors["scores"]["writing score"]["missing"], 2)

    def test_rejects_missing_required_columns(self) -> None:
        with self.assertRaisesRegex(ValueError, "Missing required columns"):
            summarize_frame(pd.DataFrame({"gender": ["female"]}))


if __name__ == "__main__":
    unittest.main()
