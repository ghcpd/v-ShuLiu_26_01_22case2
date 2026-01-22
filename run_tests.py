"""Unified test runner for dep_upgrade_case_001.

This script discovers and runs all tests under tests/ using pytest when
available, otherwise falling back to unittest. It returns exit code 0
only when all tests pass, non-zero on any failure or error.

No custom success banners are printed; success is indicated by the exit
code and standard test framework output.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TESTS_DIR = ROOT / "tests"


def main(argv: list[str] | None = None) -> int:
    args = argv or sys.argv[1:]

    try:
        import pytest
    except ImportError:
        # Fallback to unittest
        import unittest

        loader = unittest.defaultTestLoader
        suite = loader.discover(str(TESTS_DIR), pattern="test*.py")
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        
        # Return proper exit code based on test results
        if result.wasSuccessful():
            return 0
        return 1
    else:
        # Use pytest
        cmd_args = [str(TESTS_DIR)] + args
        exit_code = pytest.main(cmd_args)
        return exit_code


if __name__ == "__main__":
    sys.exit(main())
