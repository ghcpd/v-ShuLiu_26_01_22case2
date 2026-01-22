"""Unified dependency installer for metrics-dashboard-dep-upgrade.

This script installs dependencies based on the active profile in settings.json.
Supports both legacy and target profiles for backward compatibility.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def get_active_profile() -> str:
    """Get the active profile from settings.json."""
    settings_file = ROOT / "config" / "settings.json"
    if not settings_file.exists():
        print(f"[install] settings.json not found at {settings_file}; using 'target' as default.")
        return "target"

    with settings_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get("active_profile", "target")


def get_dependencies(profile: str) -> dict[str, str]:
    """Get dependencies for the given profile."""
    config_file = ROOT / "config" / f"dependencies_{profile}.json"
    if not config_file.exists():
        print(f"[install] {config_file} not found; no dependencies to install.")
        return {}

    with config_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get("dependencies", {})


def install_dependencies(deps: dict[str, str]) -> int:
    """Install the given dependencies using pip."""
    if not deps:
        print("[install] No dependencies to install.")
        return 0

    parts = [sys.executable, "-m", "pip", "install"]
    for name, spec in deps.items():
        parts.append(f"{name}{spec}")

    print(f"[install] Running: {' '.join(parts)}")
    return subprocess.call(parts)


def main() -> int:
    profile = get_active_profile()
    print(f"[install] Using profile: {profile}")

    deps = get_dependencies(profile)
    if not deps:
        return 1

    return install_dependencies(deps)


if __name__ == "__main__":
    raise SystemExit(main())