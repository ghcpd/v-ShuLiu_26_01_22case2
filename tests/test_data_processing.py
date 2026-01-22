"""Tests for the data processing module (business logic).

These tests verify that the core business logic for loading numbers and
computing statistics remains stable during dependency upgrades.
"""

import tempfile
import unittest
from pathlib import Path

from app.data_processing import compute_statistics, load_numbers


class TestLoadNumbers(unittest.TestCase):
    """Test cases for load_numbers function."""

    def test_load_numbers_from_valid_file(self) -> None:
        """Test loading numbers from a valid file."""
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, suffix=".txt", encoding="utf-8"
        ) as f:
            f.write("10.0\n20.0\n30.0\n")
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0, 30.0])
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_with_comments(self) -> None:
        """Test that comments are ignored."""
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, suffix=".txt", encoding="utf-8"
        ) as f:
            f.write("# This is a comment\n10.0\n# Another comment\n20.0\n")
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0])
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_with_empty_lines(self) -> None:
        """Test that empty lines are ignored."""
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, suffix=".txt", encoding="utf-8"
        ) as f:
            f.write("10.0\n\n20.0\n  \n30.0\n")
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [10.0, 20.0, 30.0])
        finally:
            Path(temp_path).unlink()

    def test_load_numbers_nonexistent_file(self) -> None:
        """Test that a default dataset is returned for nonexistent files."""
        numbers = load_numbers("nonexistent_file.txt")
        self.assertEqual(numbers, [10.0, 20.0, 30.0, 40.0])

    def test_load_numbers_empty_file(self) -> None:
        """Test loading from an empty file."""
        with tempfile.NamedTemporaryFile(
            mode="w", delete=False, suffix=".txt", encoding="utf-8"
        ) as f:
            temp_path = f.name

        try:
            numbers = load_numbers(temp_path)
            self.assertEqual(numbers, [])
        finally:
            Path(temp_path).unlink()


class TestComputeStatistics(unittest.TestCase):
    """Test cases for compute_statistics function."""

    def test_compute_statistics_normal_values(self) -> None:
        """Test statistics computation with normal values."""
        values = [10.0, 20.0, 30.0, 40.0]
        stats = compute_statistics(values)
        
        self.assertEqual(stats["count"], 4)
        self.assertEqual(stats["mean"], 25.0)
        self.assertEqual(stats["min"], 10.0)
        self.assertEqual(stats["max"], 40.0)

    def test_compute_statistics_single_value(self) -> None:
        """Test statistics with a single value."""
        values = [42.0]
        stats = compute_statistics(values)
        
        self.assertEqual(stats["count"], 1)
        self.assertEqual(stats["mean"], 42.0)
        self.assertEqual(stats["min"], 42.0)
        self.assertEqual(stats["max"], 42.0)

    def test_compute_statistics_empty_list(self) -> None:
        """Test statistics with an empty list."""
        values = []
        stats = compute_statistics(values)
        
        self.assertEqual(stats["count"], 0)
        self.assertEqual(stats["mean"], 0.0)
        self.assertEqual(stats["min"], 0.0)
        self.assertEqual(stats["max"], 0.0)

    def test_compute_statistics_negative_values(self) -> None:
        """Test statistics with negative values."""
        values = [-10.0, -5.0, 0.0, 5.0, 10.0]
        stats = compute_statistics(values)
        
        self.assertEqual(stats["count"], 5)
        self.assertEqual(stats["mean"], 0.0)
        self.assertEqual(stats["min"], -10.0)
        self.assertEqual(stats["max"], 10.0)

    def test_compute_statistics_from_iterable(self) -> None:
        """Test that function accepts any iterable, not just lists."""
        values = (1.0, 2.0, 3.0)  # tuple
        stats = compute_statistics(values)
        
        self.assertEqual(stats["count"], 3)
        self.assertEqual(stats["mean"], 2.0)
        self.assertEqual(stats["min"], 1.0)
        self.assertEqual(stats["max"], 3.0)


if __name__ == "__main__":
    unittest.main()
