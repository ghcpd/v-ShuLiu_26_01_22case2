"""Tests for data processing and reporting business logic.

These tests verify that the observable behavior of the app remains
consistent across dependency upgrades.
"""

import unittest
from pathlib import Path
import tempfile

from app.data_processing import load_numbers, compute_statistics
from app.report import format_report


class TestLoadNumbers(unittest.TestCase):
    """Tests for load_numbers function."""

    def test_load_numbers_default_when_file_missing(self) -> None:
        """When file does not exist, return default dataset."""
        numbers = load_numbers("/nonexistent/path/file.txt")
        self.assertEqual(numbers, [10.0, 20.0, 30.0, 40.0])

    def test_load_numbers_from_file(self) -> None:
        """Load numbers from a file with one float per line."""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as f:
            f.write("10.5\n20.3\n30.1\n")
            f.flush()
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(len(numbers), 3)
            self.assertAlmostEqual(numbers[0], 10.5)
            self.assertAlmostEqual(numbers[1], 20.3)
            self.assertAlmostEqual(numbers[2], 30.1)
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_ignores_comments(self) -> None:
        """Comments starting with # are ignored."""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as f:
            f.write("# This is a comment\n10.0\n# Another comment\n20.0\n")
            f.flush()
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0])
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_ignores_empty_lines(self) -> None:
        """Empty lines are ignored."""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as f:
            f.write("10.0\n\n20.0\n   \n30.0\n")
            f.flush()
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0, 30.0])
        finally:
            Path(temp_path).unlink()


class TestComputeStatistics(unittest.TestCase):
    """Tests for compute_statistics function."""

    def test_compute_statistics_empty_list(self) -> None:
        """Statistics for empty list returns zeros."""
        stats = compute_statistics([])
        self.assertEqual(stats["count"], 0)
        self.assertEqual(stats["mean"], 0.0)
        self.assertEqual(stats["min"], 0.0)
        self.assertEqual(stats["max"], 0.0)

    def test_compute_statistics_single_value(self) -> None:
        """Statistics for single value."""
        stats = compute_statistics([42.0])
        self.assertEqual(stats["count"], 1)
        self.assertAlmostEqual(stats["mean"], 42.0)
        self.assertAlmostEqual(stats["min"], 42.0)
        self.assertAlmostEqual(stats["max"], 42.0)

    def test_compute_statistics_multiple_values(self) -> None:
        """Statistics for multiple values."""
        stats = compute_statistics([10.0, 20.0, 30.0, 40.0])
        self.assertEqual(stats["count"], 4)
        self.assertAlmostEqual(stats["mean"], 25.0)
        self.assertAlmostEqual(stats["min"], 10.0)
        self.assertAlmostEqual(stats["max"], 40.0)

    def test_compute_statistics_negative_values(self) -> None:
        """Statistics handle negative values correctly."""
        stats = compute_statistics([-10.0, 0.0, 10.0])
        self.assertEqual(stats["count"], 3)
        self.assertAlmostEqual(stats["mean"], 0.0)
        self.assertAlmostEqual(stats["min"], -10.0)
        self.assertAlmostEqual(stats["max"], 10.0)


class TestFormatReport(unittest.TestCase):
    """Tests for format_report function."""

    def test_format_report_structure(self) -> None:
        """Report has expected structure and format."""
        stats = {"count": 4, "mean": 25.0, "min": 10.0, "max": 40.0}
        report = format_report(stats)

        lines = report.strip().split("\n")
        self.assertEqual(len(lines), 6)
        self.assertEqual(lines[0], "Metrics summary")
        self.assertEqual(lines[1], "-" * 14)

    def test_format_report_content(self) -> None:
        """Report contains correct values."""
        stats = {"count": 4, "mean": 25.0, "min": 10.0, "max": 40.0}
        report = format_report(stats)

        self.assertIn("count: 4", report)
        self.assertIn("mean: 25.0", report)
        self.assertIn("min: 10.0", report)
        self.assertIn("max: 40.0", report)

    def test_format_report_ends_with_newline(self) -> None:
        """Report ends with a newline."""
        stats = {"count": 0, "mean": 0.0, "min": 0.0, "max": 0.0}
        report = format_report(stats)
        self.assertTrue(report.endswith("\n"))

    def test_format_report_empty_stats(self) -> None:
        """Report handles missing statistics gracefully."""
        stats = {}
        report = format_report(stats)

        self.assertIn("count: 0", report)
        # When stats are empty, missing values return None
        self.assertIn("mean: None", report)
        self.assertIn("min: None", report)
        self.assertIn("max: None", report)


class TestEndToEndBehavior(unittest.TestCase):
    """Integration tests for end-to-end behavior."""

    def test_default_data_pipeline(self) -> None:
        """Test full pipeline with default data."""
        numbers = load_numbers("/nonexistent/file.txt")
        stats = compute_statistics(numbers)
        report = format_report(stats)

        # Verify expected default data processing
        self.assertEqual(stats["count"], 4)
        self.assertAlmostEqual(stats["mean"], 25.0)
        self.assertAlmostEqual(stats["min"], 10.0)
        self.assertAlmostEqual(stats["max"], 40.0)

        # Verify report format
        self.assertIn("Metrics summary", report)
        self.assertIn("count: 4", report)

    def test_custom_data_pipeline(self) -> None:
        """Test full pipeline with custom data file."""
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False, encoding="utf-8"
        ) as f:
            f.write("5.0\n15.0\n25.0\n")
            f.flush()
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            stats = compute_statistics(numbers)
            report = format_report(stats)

            # Verify expected processing
            self.assertEqual(stats["count"], 3)
            self.assertAlmostEqual(stats["mean"], 15.0)
            self.assertAlmostEqual(stats["min"], 5.0)
            self.assertAlmostEqual(stats["max"], 25.0)

            # Verify report format
            self.assertIn("count: 3", report)
            self.assertIn("mean: 15.0", report)
        finally:
            Path(temp_path).unlink()


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
