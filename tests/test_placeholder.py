"""Tests for metrics-dashboard-dep-upgrade."""

import tempfile
import unittest
from pathlib import Path

from app import load_numbers, compute_statistics, format_report


class TestDataProcessing(unittest.TestCase):
    def test_load_numbers_from_file(self) -> None:
        """Test loading numbers from a file."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("10.0\n20.0\n30.0\n")
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0, 30.0])
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_default(self) -> None:
        """Test loading default numbers when file doesn't exist."""
        numbers = load_numbers("nonexistent.txt")
        self.assertEqual(numbers, [10.0, 20.0, 30.0, 40.0])

    def test_load_numbers_with_comments(self) -> None:
        """Test loading numbers ignoring comments and empty lines."""
        with tempfile.NamedTemporaryFile(mode="w", suffix=".txt", delete=False) as f:
            f.write("# comment\n\n10.0\n# another\n20.0\n")
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0])
        finally:
            Path(temp_path).unlink()

    def test_compute_statistics(self) -> None:
        """Test computing statistics."""
        values = [10.0, 20.0, 30.0, 40.0]
        stats = compute_statistics(values)
        self.assertEqual(stats["count"], 4)
        self.assertAlmostEqual(stats["mean"], 25.0)
        self.assertEqual(stats["min"], 10.0)
        self.assertEqual(stats["max"], 40.0)

    def test_compute_statistics_empty(self) -> None:
        """Test computing statistics for empty list."""
        stats = compute_statistics([])
        self.assertEqual(stats["count"], 0)
        self.assertEqual(stats["mean"], 0.0)
        self.assertEqual(stats["min"], 0.0)
        self.assertEqual(stats["max"], 0.0)


class TestReport(unittest.TestCase):
    def test_format_report(self) -> None:
        """Test formatting the report."""
        stats = {"count": 4, "mean": 25.0, "min": 10.0, "max": 40.0}
        report = format_report(stats)
        expected = (
            "Metrics summary\n"
            "--------------\n"
            "count: 4\n"
            "mean: 25.0\n"
            "min: 10.0\n"
            "max: 40.0\n"
        )
        self.assertEqual(report, expected)


if __name__ == "__main__":
    unittest.main()
