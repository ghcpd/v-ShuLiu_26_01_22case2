import os
from pathlib import Path
import tempfile

from app.data_processing import load_numbers, compute_statistics


def test_load_numbers_default():
    # non-existent file -> deterministic default
    arr = load_numbers("nonexistent_file.txt")
    assert arr == [10.0, 20.0, 30.0, 40.0]


def test_load_numbers_from_file(tmp_path: Path):
    p = tmp_path / "nums.txt"
    p.write_text("# comment\n1.5\n2.5\n\n3.0\n")
    arr = load_numbers(p)
    assert arr == [1.5, 2.5, 3.0]


def test_compute_statistics_empty():
    stats = compute_statistics([])
    assert stats["count"] == 0
    assert stats["mean"] == 0.0


def test_compute_statistics_values():
    stats = compute_statistics([1.0, 2.0, 3.0])
    assert stats == {"count": 3, "mean": 2.0, "min": 1.0, "max": 3.0}
