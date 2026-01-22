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
    except Exception:  # pragma: no cover - tests will cover both branches
        import unittest

        suite = unittest.defaultTestLoader.discover(str(TESTS_DIR))
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        return 0 if result.wasSuccessful() else 1
    else:
        # Use pytest programmatically so we can propagate its exit code
        # without spawning a subprocess. This keeps the runner simple and
        # portable across environments.
        # Note: pytest.main returns an exit code integer.
        rc = pytest.main([str(TESTS_DIR)])
        return int(rc)


if __name__ == "__main__":
    code = main()
    sys.exit(code)
