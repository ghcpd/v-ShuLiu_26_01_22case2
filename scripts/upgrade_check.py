"""Dependency upgrade status checker for dep_upgrade_case_001.

This script checks whether the installed environment matches the
target modern dependency set or the legacy set. It compares installed
package versions against specifications in the config files.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from packaging import version as pkg_version
from packaging.specifiers import SpecifierSet

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"


def get_installed_version(package_name: str) -> str | None:
    """Get the installed version of a package using pip show."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "show", package_name],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode == 0:
            for line in result.stdout.split("\n"):
                if line.startswith("Version:"):
                    return line.split(":", 1)[1].strip()
    except Exception:
        pass
    return None


def check_dependency_set(config_file: str, config_type: str = "runtime") -> bool:
    """Check if installed packages match config spec.
    
    Returns True if all specified packages match their version specs.
    """
    cfg_path = CONFIG_DIR / config_file
    if not cfg_path.exists():
        print(f"[check] {config_file} not found.", file=sys.stderr)
        return False

    with cfg_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    deps_to_check = {}
    if config_type in ("runtime", "all"):
        deps_to_check.update(data.get("runtime", {}))
    if config_type in ("dev", "all"):
        deps_to_check.update(data.get("dev", {}))

    all_matched = True
    for name, spec_str in deps_to_check.items():
        installed = get_installed_version(name)
        if not installed:
            print(f"  {name}: NOT INSTALLED")
            all_matched = False
            continue

        try:
            spec_set = SpecifierSet(spec_str)
            if installed in spec_set:
                print(f"  {name}: {installed} matches spec {spec_str} ✓")
            else:
                print(f"  {name}: {installed} does NOT match spec {spec_str} ✗")
                all_matched = False
        except Exception as e:
            print(f"  {name}: Error parsing spec {spec_str}: {e}")
            all_matched = False

    return all_matched


def main() -> int:
    """Check upgrade status against both legacy and target sets."""
    print("=" * 70)
    print("Dependency Upgrade Status Check")
    print("=" * 70)
    print()

    print("[legacy] Checking against legacy dependency set:")
    print("-" * 70)
    legacy_match = check_dependency_set("dependencies_legacy.json", "runtime")
    print()

    print("[target] Checking against target dependency set:")
    print("-" * 70)
    target_match = check_dependency_set("dependencies_target.json", "runtime")
    print()

    print("=" * 70)
    if target_match:
        print("[RESULT] ✓ Environment matches TARGET (modern) dependency set")
        return 0
    elif legacy_match:
        print("[RESULT] ⚠ Environment matches LEGACY dependency set")
        print("         Consider upgrading to target set with:")
        print(f"         {sys.executable} -m pip install -r {ROOT / 'requirements.txt'} --upgrade")
        return 1
    else:
        print("[RESULT] ✗ Environment matches NEITHER legacy nor target set")
        print("         Run setup/install to get a clean environment")
        return 2


if __name__ == "__main__":
    try:
        code = main()
    except ImportError as e:
        if "packaging" in str(e):
            print(
                "[ERROR] The packaging module is required for upgrade check.",
                file=sys.stderr,
            )
            print(
                f"        Install it with: {sys.executable} -m pip install packaging",
                file=sys.stderr,
            )
        raise
    raise SystemExit(code)
