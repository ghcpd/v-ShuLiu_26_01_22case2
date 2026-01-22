"""Legacy dependency installer for dep_upgrade_case_001.

This script shows the "before" state: it only knows about
config/dependencies_legacy.json and prints a single pip install
command that developers have to copy by hand. It ignores the newer
config/dependencies_target.json entirely.
"""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    cfg = ROOT / "config" / "dependencies_legacy.json"
    if not cfg.exists():
        print("[legacy] dependencies_legacy.json not found; nothing to install.")
        return

    with cfg.open("r", encoding="utf-8") as f:
        data = json.load(f)

    deps = data.get("dependencies", {})
    if not deps:
        print("[legacy] no dependencies defined; configuration is likely broken.")
        return

    parts = ["pip", "install"]
    for name, spec in deps.items():
        parts.append(f"{name}{spec}")
    command = " ".join(parts)

    print("[legacy] Generated install command (outdated, for reference only):")
    print(command)


if __name__ == "__main__":
    main()
