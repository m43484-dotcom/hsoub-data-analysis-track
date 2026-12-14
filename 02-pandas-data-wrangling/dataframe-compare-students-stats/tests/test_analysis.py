import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

import pandas as pd

from student_stats.analysis import load_data, summarize_scores


class AnalysisTests(unittest.TestCase):
    def test_summarize_scores_returns_expected_statistics(self):
        data = pd.DataFrame(
            {
                "Math": [50, 100, 100],
                "Reading": [40, 60, 80],
                "Writing": [30, 60, 90],
            }
        )

        result = summarize_scores(data)

        self.assertEqual(list(result.index), [
            "Count", "Min", "Max", "Mean", "Median", "Std", "Mode"
        ])
        self.assertEqual(result.loc["Mean", "Math"], 250 / 3)
        self.assertEqual(result.loc["Mode", "Math"], 100)
        self.assertEqual(result.loc["Median", "Reading"], 60)

    def test_load_data_normalizes_columns_and_rejects_out_of_range_scores(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "scores.csv"
            path.write_text(
                "gender,math score,reading score,writing score\nfemale,75,80,85\n",
                encoding="utf-8",
            )
            data = load_data(path)
            self.assertEqual(data.loc[0, "Math"], 75)

            path.write_text(
                "gender,math score,reading score,writing score\nfemale,101,80,85\n",
                encoding="utf-8",
            )
            with self.assertRaisesRegex(ValueError, "between 0 and 100"):
                load_data(path)


if __name__ == "__main__":
    unittest.main()
