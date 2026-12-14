import tempfile
import unittest
from pathlib import Path

from src.customer_behavior_analysis import churn_rates_by_category, load_data


class CustomerBehaviorAnalysisTests(unittest.TestCase):
    def test_load_data_parses_decimal_comma_and_normalizes_columns(self):
        with tempfile.TemporaryDirectory() as directory:
            data_path = Path(directory) / "sample.csv"
            data_path.write_text(
                "avg order value;push status;churn\n12,5;yes;1\n10,0;no;0\n",
                encoding="utf-8",
            )

            data = load_data(data_path)

        self.assertEqual(list(data.columns), ["avg_order_value", "push_status", "churn"])
        self.assertEqual(data["avg_order_value"].tolist(), [12.5, 10.0])

    def test_churn_rates_are_calculated_per_category(self):
        import pandas as pd

        data = pd.DataFrame(
            {
                "location_code": [408, 408, 510],
                "push_status": ["yes", "no", "yes"],
                "credit_card_info_save": ["yes", "yes", "no"],
                "churn": [1, 0, 1],
            }
        )

        result = churn_rates_by_category(data)
        location_408 = result[
            (result["category"] == "location_code")
            & (result["category_value"] == 408)
        ].iloc[0]

        self.assertEqual(location_408["customers"], 2)
        self.assertEqual(location_408["churn_rate"], 0.5)

    def test_load_data_rejects_non_binary_target(self):
        with tempfile.TemporaryDirectory() as directory:
            data_path = Path(directory) / "invalid.csv"
            data_path.write_text("churn\n2\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "only 0 and 1"):
                load_data(data_path)

    def test_load_data_rejects_missing_target(self):
        with tempfile.TemporaryDirectory() as directory:
            data_path = Path(directory) / "missing.csv"
            data_path.write_text("churn;value\n;1\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "cannot contain missing"):
                load_data(data_path)


if __name__ == "__main__":
    unittest.main()
