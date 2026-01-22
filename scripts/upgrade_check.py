"""Naive upgrade check script for dep_upgrade_case_001.

This script tries to answer the question "are we on the target
dependency set?" but in a very brittle way that only looks at one
requirements file and ignores config/dependencies_target.json.

Solvers are expected to replace or refactor this logic into a
reliable upgrade check as part of the exercise.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    req = ROOT / "requirements.txt"
    if not req.exists():
        print("[check] requirements.txt not found; assuming legacy environment.")
        return 1

    text = req.read_text(encoding="utf-8")
    if "pandas==1.3.5" in text:
        print("[check] Detected legacy pandas pin; upgrade not applied.")
        return 1

    print("[check] Cannot see the legacy pin; assuming (maybe) upgraded.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
