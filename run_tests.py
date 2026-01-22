"""Unified test runner for metrics-dashboard-dep-upgrade.

This script discovers and runs all tests under tests/, using pytest if available,
otherwise falling back to unittest. Returns proper exit codes.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"


def main(argv: list[str] | None = None) -> int:
    _ = argv or sys.argv[1:]

    try:
        import pytest  # type: ignore
        print("Using pytest for test execution.")
        cmd = [sys.executable, "-m", "pytest", str(TESTS_DIR), "-v"]
        return subprocess.call(cmd)
    except ImportError:
        import unittest
        print("Using unittest for test execution.")
        loader = unittest.TestLoader()
        suite = loader.discover(str(TESTS_DIR))
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
