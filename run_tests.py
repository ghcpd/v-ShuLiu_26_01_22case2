"""Baseline unified test runner for dep_upgrade_case_001.

This script is intentionally imperfect. It can discover and run tests
under tests/, but it violates several final requirements:
- It may always exit with code 0, even when tests fail.
- It prints a custom success banner when all tests pass.

The solving model must turn this into a fully compliant test entry
script as described in prompt.txt.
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
    except ImportError:  # pragma: no cover
        import unittest

        suite = unittest.defaultTestLoader.discover(str(TESTS_DIR))
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        if result.wasSuccessful():
            print("ALL TESTS PASSED (unittest baseline)")
            return 0
        return 1
    else:  # pragma: no cover
        cmd = [sys.executable, "-m", "pytest", str(TESTS_DIR)]
        return subprocess.call(cmd)


if __name__ == "__main__":
    code = main()
    # BUG: ignore real exit code in the baseline.
    sys.exit(0)
