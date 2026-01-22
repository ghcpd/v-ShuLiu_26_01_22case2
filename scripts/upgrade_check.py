"""Dependency upgrade check script for dep_upgrade_case_001.

This script verifies whether the environment has the target dependency
set installed by checking actual installed package versions against
config/dependencies_target.json.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def get_installed_version(package_name: str) -> str | None:
    """Get the installed version of a package using pip show."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "show", package_name],
            capture_output=True,
            text=True,
            check=False,
        )
        if result.returncode != 0:
            return None
        
        for line in result.stdout.splitlines():
            if line.startswith("Version:"):
                return line.split(":", 1)[1].strip()
        return None
    except Exception:
        return None


def parse_version_spec(spec: str) -> tuple[str, str]:
    """Parse a version specification like '>=2.0,<3.0' into operator and version."""
    # For simplicity, just return the spec for comparison purposes
    return spec.strip(), spec.strip()


def check_version_matches(installed: str, spec: str) -> bool:
    """Check if installed version satisfies the spec (simplified check)."""
    # For specs like ">=2.0,<3.0", do a basic numeric comparison
    # This is a simplified check; in production, use packaging.specifiers
    
    if spec.startswith("=="):
        required = spec[2:].strip()
        return installed == required
    
    if spec.startswith(">="):
        # Extract first requirement like ">=2.0"
        parts = spec.split(",")
        for part in parts:
            part = part.strip()
            if part.startswith(">="):
                min_version = part[2:].strip()
                # Simple major version check
                try:
                    installed_major = int(installed.split(".")[0])
                    required_major = int(min_version.split(".")[0])
                    if installed_major < required_major:
                        return False
                except (ValueError, IndexError):
                    return False
            elif part.startswith("<"):
                max_version = part[1:].strip()
                try:
                    installed_major = int(installed.split(".")[0])
                    required_major = int(max_version.split(".")[0])
                    if installed_major >= required_major:
                        return False
                except (ValueError, IndexError):
                    return False
        return True
    
    return True  # Unknown format, assume it's okay


def main() -> int:
    target_config = ROOT / "config" / "dependencies_target.json"
    if not target_config.exists():
        print("[check] dependencies_target.json not found.")
        return 1
    
    with target_config.open("r", encoding="utf-8") as f:
        data = json.load(f)
    
    target_deps = data.get("dependencies", {})
    if not target_deps:
        print("[check] No target dependencies defined.")
        return 0
    
    all_match = True
    for package, spec in target_deps.items():
        installed = get_installed_version(package)
        if installed is None:
            print(f"[check] ✗ {package} is not installed")
            all_match = False
        elif check_version_matches(installed, spec):
            print(f"[check] ✓ {package} {installed} matches {spec}")
        else:
            print(f"[check] ✗ {package} {installed} does not match {spec}")
            all_match = False
    
    if all_match:
        print("[check] All dependencies match target configuration.")
        return 0
    else:
        print("[check] Some dependencies do not match target. Run upgrade.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
