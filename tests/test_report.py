"""Tests for the report formatting module (business logic).

These tests verify that the report formatting remains stable and
produces the expected output format during dependency upgrades.
"""

import unittest

from app.report import format_report


class TestFormatReport(unittest.TestCase):
    """Test cases for format_report function."""

    def test_format_report_normal_stats(self) -> None:
        """Test report formatting with normal statistics."""
        stats = {
            "count": 4,
            "mean": 25.0,
            "min": 10.0,
            "max": 40.0,
        }
        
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

    def test_format_report_zero_values(self) -> None:
        """Test report formatting with zero statistics."""
        stats = {
            "count": 0,
            "mean": 0.0,
            "min": 0.0,
            "max": 0.0,
        }
        
        report = format_report(stats)
        
        expected = (
            "Metrics summary\n"
            "--------------\n"
            "count: 0\n"
            "mean: 0.0\n"
            "min: 0.0\n"
            "max: 0.0\n"
        )
        
        self.assertEqual(report, expected)

    def test_format_report_floating_point_precision(self) -> None:
        """Test that floating point values are formatted correctly."""
        stats = {
            "count": 3,
            "mean": 33.333333333333336,
            "min": 10.5,
            "max": 50.75,
        }
        
        report = format_report(stats)
        
        # Verify the structure is correct
        self.assertIn("Metrics summary", report)
        self.assertIn("count: 3", report)
        self.assertIn("mean:", report)
        self.assertIn("min:", report)
        self.assertIn("max:", report)

    def test_format_report_missing_keys(self) -> None:
        """Test report formatting when some keys are missing."""
        stats = {}
        
        report = format_report(stats)
        
        # Should still produce a report with None values
        self.assertIn("Metrics summary", report)
        self.assertIn("count: 0", report)
        self.assertIn("mean: None", report)

    def test_format_report_ends_with_newline(self) -> None:
        """Test that the report ends with a newline."""
        stats = {"count": 1, "mean": 10.0, "min": 10.0, "max": 10.0}
        report = format_report(stats)
        self.assertTrue(report.endswith("\n"))

    def test_format_report_has_separator_line(self) -> None:
        """Test that the report includes the separator line."""
        stats = {"count": 1, "mean": 10.0, "min": 10.0, "max": 10.0}
        report = format_report(stats)
        self.assertIn("--------------", report)


if __name__ == "__main__":
    unittest.main()
