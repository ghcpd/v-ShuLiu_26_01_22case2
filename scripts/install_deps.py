"""Modern dependency installer for dep_upgrade_case_001.

This script installs dependencies based on the active profile in
config/settings.json. It can install from either legacy or target
dependency sets, or from requirements files directly.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_settings() -> dict:
    """Load settings.json to determine active profile."""
    settings_path = ROOT / "config" / "settings.json"
    if not settings_path.exists():
        return {"active_profile": "target"}
    
    with settings_path.open("r", encoding="utf-8") as f:
        return json.load(f)


def get_dependencies_from_config(profile: str) -> dict:
    """Load dependencies from config JSON file."""
    config_file = ROOT / "config" / f"dependencies_{profile}.json"
    if not config_file.exists():
        raise FileNotFoundError(f"Config file not found: {config_file}")
    
    with config_file.open("r", encoding="utf-8") as f:
        data = json.load(f)
    
    return data.get("dependencies", {})


def install_from_requirements(requirements_file: str, dev: bool = False) -> int:
    """Install dependencies from requirements.txt or requirements-dev.txt."""
    if dev:
        req_path = ROOT / "requirements-dev.txt"
    else:
        req_path = ROOT / requirements_file
    
    if not req_path.exists():
        print(f"[install] Requirements file not found: {req_path}")
        return 1
    
    print(f"[install] Installing from {req_path.name}...")
    cmd = [sys.executable, "-m", "pip", "install", "-r", str(req_path)]
    return subprocess.call(cmd)


def install_from_config(profile: str) -> int:
    """Install dependencies from config JSON."""
    try:
        deps = get_dependencies_from_config(profile)
    except FileNotFoundError as e:
        print(f"[install] Error: {e}")
        return 1
    
    if not deps:
        print(f"[install] No dependencies defined in {profile} profile.")
        return 0
    
    print(f"[install] Installing {profile} dependencies...")
    packages = [f"{name}{spec}" for name, spec in deps.items()]
    cmd = [sys.executable, "-m", "pip", "install"] + packages
    return subprocess.call(cmd)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Install dependencies for metrics-dashboard-dep-upgrade"
    )
    parser.add_argument(
        "--profile",
        choices=["legacy", "target"],
        help="Install from specific config profile (legacy or target)",
    )
    parser.add_argument(
        "--dev",
        action="store_true",
        help="Install development dependencies (from requirements-dev.txt)",
    )
    parser.add_argument(
        "--requirements",
        action="store_true",
        help="Install from requirements.txt (default for production)",
    )
    
    args = parser.parse_args()
    
    # If specific profile requested, install from config
    if args.profile:
        return install_from_config(args.profile)
    
    # If dev flag, install dev dependencies
    if args.dev:
        return install_from_requirements("requirements-dev.txt", dev=True)
    
    # Default: install from requirements.txt
    if args.requirements or (not args.profile and not args.dev):
        return install_from_requirements("requirements.txt", dev=False)
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
