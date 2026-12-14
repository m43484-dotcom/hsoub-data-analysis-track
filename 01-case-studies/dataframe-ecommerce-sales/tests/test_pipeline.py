import csv
import tempfile
import unittest
from pathlib import Path

from sales_analysis import run_analysis


class SalesPipelineTests(unittest.TestCase):
    def test_cleans_bad_rows_and_reports_by_actual_order_date(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            raw_dir = root / "raw"
            processed_dir = root / "processed"
            reports_dir = root / "reports"
            raw_dir.mkdir()
            source = raw_dir / "misleading_month_name.csv"

            with source.open("w", encoding="utf-8", newline="") as output:
                writer = csv.writer(output)
                writer.writerow(
                    [
                        "Order ID",
                        "Product",
                        "Quantity Ordered",
                        "Price Each",
                        "Order Date",
                        "Purchase Address",
                    ]
                )
                writer.writerow(
                    ["1", "Widget", "2", "3.50", "01/02/19 13:15", "1 Main St, Boston, MA 02108"]
                )
                writer.writerow(["", "", "", "", "", ""])
                writer.writerow(
                    [
                        "Order ID",
                        "Product",
                        "Quantity Ordered",
                        "Price Each",
                        "Order Date",
                        "Purchase Address",
                    ]
                )

            result = run_analysis(raw_dir, processed_dir, reports_dir)

            self.assertEqual(result, {"clean_rows": 1, "rejected_rows": 2})
            with (processed_dir / "sales_clean.csv").open(
                encoding="utf-8-sig", newline=""
            ) as input_file:
                clean = list(csv.DictReader(input_file))
            self.assertEqual(clean[0]["Year-Month"], "2019-01")
            self.assertEqual(clean[0]["City"], "Boston")
            self.assertEqual(clean[0]["Revenue"], "7.00")

            with (reports_dir / "monthly_sales.csv").open(
                encoding="utf-8-sig", newline=""
            ) as input_file:
                monthly = list(csv.DictReader(input_file))
            self.assertEqual(monthly[0]["Unique Orders"], "1")
            self.assertEqual(monthly[0]["Revenue"], "7.00")

    def test_requires_at_least_one_csv_source(self):
        with tempfile.TemporaryDirectory() as temporary_directory:
            root = Path(temporary_directory)
            raw_dir = root / "raw"
            raw_dir.mkdir()
            with self.assertRaises(FileNotFoundError):
                run_analysis(raw_dir, root / "processed", root / "reports")


if __name__ == "__main__":
    unittest.main()
