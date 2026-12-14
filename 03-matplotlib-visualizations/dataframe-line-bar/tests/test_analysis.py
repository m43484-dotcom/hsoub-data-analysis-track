import tempfile
import unittest
from pathlib import Path

import pandas as pd

from car_malfunctions.analysis import create_figures, load_datasets


class AnalysisTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary_directory = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary_directory.name)
        self.data_dir = self.root / "data"
        self.data_dir.mkdir()
        pd.DataFrame(
            {
                "Age": [5, 10],
                "malfunctions": [6, 10],
                "DaysOff": [15, 20],
            }
        ).to_csv(self.data_dir / "car_malfunctions.csv", index=False)
        pd.DataFrame(
            {
                "Name": ["Toyota", "BMW"],
                "Malfunctions": [15, 30],
            }
        ).to_csv(self.data_dir / "car_malfunctions_2.csv", index=False)

    def tearDown(self) -> None:
        self.temporary_directory.cleanup()

    def test_load_datasets_reads_both_sources(self) -> None:
        age_data, manufacturer_data = load_datasets(self.data_dir)

        self.assertEqual(age_data["Age"].tolist(), [5, 10])
        self.assertEqual(manufacturer_data["Name"].tolist(), ["Toyota", "BMW"])

    def test_create_figures_writes_both_charts(self) -> None:
        figure_paths = create_figures(self.data_dir, self.root / "figures")

        self.assertEqual(len(figure_paths), 2)
        self.assertTrue(all(path.is_file() and path.stat().st_size > 0 for path in figure_paths))

    def test_load_datasets_reports_missing_columns(self) -> None:
        pd.DataFrame({"Age": [5]}).to_csv(self.data_dir / "car_malfunctions.csv", index=False)

        with self.assertRaisesRegex(ValueError, "missing required columns"):
            load_datasets(self.data_dir)


if __name__ == "__main__":
    unittest.main()
