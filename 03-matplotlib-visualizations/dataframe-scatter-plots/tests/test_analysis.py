import tempfile
import unittest
from pathlib import Path

from src.analysis import create_outputs, load_data


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class AnalysisTests(unittest.TestCase):
    def test_loads_dataset_with_expected_columns_and_rows(self) -> None:
        data = load_data(PROJECT_ROOT / "data" / "car_malfunctions.csv")

        self.assertEqual(list(data.columns), ["Age", "malfunctions", "DaysOff"])
        self.assertEqual(len(data), 6)
        self.assertEqual(data.iloc[-1]["Age"], 40)

    def test_rejects_dataset_missing_required_columns(self) -> None:
        with tempfile.TemporaryDirectory() as temporary_directory:
            csv_path = Path(temporary_directory) / "incomplete.csv"
            csv_path.write_text("Age,malfunctions\n5,6\n", encoding="utf-8")

            with self.assertRaisesRegex(ValueError, "missing required columns"):
                load_data(csv_path)

    def test_creates_statistics_and_chart(self) -> None:
        data = load_data(PROJECT_ROOT / "data" / "car_malfunctions.csv")
        with tempfile.TemporaryDirectory() as temporary_directory:
            statistics_path, chart_path = create_outputs(data, temporary_directory)

            self.assertTrue(statistics_path.is_file())
            self.assertTrue(chart_path.is_file())
            self.assertGreater(chart_path.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()
