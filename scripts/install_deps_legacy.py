"""Dependency installation helper for dep_upgrade_case_001.

This script provides installation commands for both legacy and target
dependency sets. It reads from the normalized JSON configuration files
and generates appropriate pip install commands.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"


def load_dependencies(config_file: str, config_type: str = "runtime") -> dict:
    """Load dependencies from JSON config file.
    
    Args:
        config_file: Path to JSON config file (legacy or target)
        config_type: One of "runtime" or "dev" (or "all" for both)
    
    Returns:
        Dictionary of {name: spec} dependency pairs
    """
    cfg_path = CONFIG_DIR / config_file
    if not cfg_path.exists():
        print(f"[install] {config_file} not found.", file=sys.stderr)
        return {}

    with cfg_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    result = {}
    if config_type in ("runtime", "all"):
        result.update(data.get("runtime", {}))
    if config_type in ("dev", "all"):
        result.update(data.get("dev", {}))

    return result


def generate_install_command(deps: dict, include_dev: bool = False) -> str:
    """Generate a pip install command from dependencies dict.
    
    Args:
        deps: Dictionary of {name: spec} pairs
        include_dev: If True, include dev dependencies
    
    Returns:
        Command string for pip install
    """
    if not deps:
        return ""

    parts = [sys.executable, "-m", "pip", "install"]
    for name, spec in sorted(deps.items()):
        parts.append(f"{name}{spec}")

    return " ".join(parts)


def main() -> int:
    """Print installation instructions for both legacy and target sets."""
    print("=" * 70)
    print("Dependency Installation Helper for metrics-dashboard-dep-upgrade")
    print("=" * 70)
    print()

    # Legacy set
    print("[legacy] Historical dependency set (for reference)")
    print("-" * 70)
    legacy_runtime = load_dependencies("dependencies_legacy.json", "runtime")
    legacy_dev = load_dependencies("dependencies_legacy.json", "dev")
    
    if legacy_runtime:
        cmd = generate_install_command(legacy_runtime)
        print("Runtime dependencies:")
        print(f"  {cmd}")
    if legacy_dev:
        cmd = generate_install_command(legacy_dev)
        print("Dev dependencies:")
        print(f"  {cmd}")
    print()

    # Target set
    print("[target] Modern dependency set (recommended)")
    print("-" * 70)
    target_runtime = load_dependencies("dependencies_target.json", "runtime")
    target_dev = load_dependencies("dependencies_target.json", "dev")

    if target_runtime:
        cmd = generate_install_command(target_runtime)
        print("Runtime dependencies:")
        print(f"  {cmd}")
    if target_dev:
        cmd = generate_install_command(target_dev)
        print("Dev/test dependencies:")
        print(f"  {cmd}")
    print()

    # Recommend using requirements files
    print("[recommended] Use requirements files instead:")
    print("-" * 70)
    print("For runtime only:")
    print(f"  {sys.executable} -m pip install -r {ROOT / 'requirements.txt'}")
    print()
    print("For development/testing (includes runtime):")
    print(f"  {sys.executable} -m pip install -r {ROOT / 'requirements-dev.txt'}")
    print()

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
