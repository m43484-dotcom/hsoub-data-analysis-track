import unittest

import pandas as pd

from student_exams.statistics import (
    SCORE_COLUMNS,
    analyze_dataset,
    calculate_quantile,
    load_dataset,
    summarize_scores,
)


class SummarizeScoresTests(unittest.TestCase):
    def test_summarize_scores_returns_expected_statistics(self) -> None:
        result = summarize_scores(pd.Series([0, 10, 20, 30, 40]))

        self.assertEqual(result["count"], 5)
        self.assertEqual(result["mean"], 20.0)
        self.assertEqual(result["min"], 0.0)
        self.assertEqual(result["max"], 40.0)
        self.assertEqual(result["median"], 20.0)
        self.assertEqual(result["q25"], 10.0)
        self.assertEqual(result["q50"], 20.0)
        self.assertEqual(result["q75"], 30.0)

    def test_missing_scores_are_excluded_from_statistics(self) -> None:
        result = summarize_scores(pd.Series([10, None, 30]))

        self.assertEqual(result["count"], 2)
        self.assertEqual(result["mean"], 20.0)

    def test_empty_scores_raise_a_clear_error(self) -> None:
        with self.assertRaisesRegex(ValueError, "empty score series"):
            summarize_scores(pd.Series([None]))

    def test_quantile_rejects_values_outside_zero_to_one(self) -> None:
        with self.assertRaisesRegex(ValueError, "between 0 and 1"):
            calculate_quantile(pd.Series([10, 20]), 1.1)


class DatasetTests(unittest.TestCase):
    def test_project_dataset_loads_and_has_all_subject_summaries(self) -> None:
        dataset = load_dataset("data/students_exams.csv")

        self.assertEqual(len(dataset), 1000)
        self.assertEqual(set(SCORE_COLUMNS).difference(dataset.columns), set())
        self.assertEqual(set(analyze_dataset(dataset)), set(SCORE_COLUMNS))
