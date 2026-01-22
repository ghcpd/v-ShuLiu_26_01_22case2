"""Upgrade check script for metrics-dashboard-dep-upgrade.

This script checks if the current environment matches the target dependency set.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def get_target_dependencies() -> dict[str, str]:
    """Get target dependencies."""
    config_file = ROOT / "config" / "dependencies_target.json"
    if not config_file.exists():
        print("[check] dependencies_target.json not found.")
        return {}

    with config_file.open("r", encoding="utf-8") as f:
        data = json.load(f)

    return data.get("dependencies", {})


def get_installed_versions() -> dict[str, str]:
    """Get installed versions of target packages."""
    target_deps = get_target_dependencies()
    installed = {}

    for pkg in target_deps:
        try:
            from importlib.metadata import version
            installed[pkg] = version(pkg)
        except Exception:
            installed[pkg] = None

    return installed


def check_versions(target: dict[str, str], installed: dict[str, str]) -> bool:
    """Check if installed versions satisfy target specs."""
    from packaging import version
    from packaging.specifiers import SpecifierSet

    for pkg, spec in target.items():
        if pkg not in installed or installed[pkg] is None:
            print(f"[check] {pkg} not installed.")
            return False

        try:
            spec_set = SpecifierSet(spec)
            if not spec_set.contains(version.parse(installed[pkg])):
                print(f"[check] {pkg} version {installed[pkg]} does not satisfy {spec}.")
                return False
        except Exception as e:
            print(f"[check] Error checking {pkg}: {e}")
            return False

    return True


def main() -> int:
    target = get_target_dependencies()
    if not target:
        print("[check] No target dependencies defined.")
        return 1

    installed = get_installed_versions()
    if check_versions(target, installed):
        print("[check] All target dependencies are satisfied.")
        return 0
    else:
        print("[check] Some dependencies do not match target.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
