import unittest
from pathlib import Path

import pandas as pd

from src.ecommerce_analysis import (
    load_transactions,
    summarize_by_country,
    summarize_by_country_and_gender,
    validate_transactions,
)


class EcommerceAnalysisTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = load_transactions(Path("data/Ecommerce.csv"))

    def test_country_summary_matches_source_data(self):
        summary = summarize_by_country(self.data).set_index("Country")

        self.assertEqual(int(summary.loc["KSA", "transactions"]), 19)
        self.assertEqual(int(summary.loc["KSA", "total_amount"]), 34000)
        self.assertAlmostEqual(
            summary.loc["UAE", "average_amount"], 2033.3333, places=3
        )
        self.assertEqual(summary.index[0], "KSA")

    def test_country_gender_summary_covers_all_segments(self):
        summary = summarize_by_country_and_gender(self.data)

        self.assertEqual(len(summary), 6)
        self.assertEqual(int(summary["transactions"].sum()), 52)

    def test_validation_rejects_duplicate_ids(self):
        duplicate = pd.concat([self.data, self.data.iloc[[0]]], ignore_index=True)

        with self.assertRaisesRegex(ValueError, "Id values must be unique"):
            validate_transactions(duplicate)


if __name__ == "__main__":
    unittest.main()
