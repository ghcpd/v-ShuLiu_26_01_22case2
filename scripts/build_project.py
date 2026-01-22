"""Very small build script for dep_upgrade_case_001.

Currently this script just prints information about the legacy
dependencies. It does not actually build anything or verify that the
"target" dependency set is installed. The solving model is expected to
clean this up as part of the dependency-upgrade task.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    legacy = ROOT / "config" / "dependencies_legacy.json"
    if not legacy.exists():
        print("[build] legacy dependency file missing; cannot even fake a build.")
        return 1

    with legacy.open("r", encoding="utf-8") as f:
        data = json.load(f)

    print("[build] Using legacy dependency description (this is the messy baseline).")
    for name, spec in data.get("dependencies", {}).items():
        print(f" - {name}{spec}")

    print("[build] No real build steps are executed in the baseline script.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
