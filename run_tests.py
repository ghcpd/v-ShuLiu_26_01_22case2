"""Unified test runner for dep_upgrade_case_001.

This script discovers and runs all tests under tests/ (and subdirectories).
It uses pytest when available, otherwise falls back to unittest.

Exit code 0 only when all tests pass; non-zero if there is any failure
or error. No custom success banners are printed.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"


def main(argv: list[str] | None = None) -> int:
    """Run tests using pytest if available, else unittest.
    
    Returns:
        0 if all tests pass, 1 if any test fails or errors occur.
    """
    _ = argv or sys.argv[1:]

    try:
        import pytest  # type: ignore
    except ImportError:  # pragma: no cover
        import unittest

        suite = unittest.defaultTestLoader.discover(str(TESTS_DIR))
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1
    else:  # pragma: no cover
        cmd = [sys.executable, "-m", "pytest", str(TESTS_DIR), "-v"]
        return subprocess.call(cmd)


if __name__ == "__main__":
    code = main()
    sys.exit(code)
