"""Build and validation script for dep_upgrade_case_001.

This script performs basic validation of the project setup, including
checking that dependencies are installed and that core modules can be
imported. It can be used as a pre-deployment or CI validation step.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Add project root to path for imports
sys.path.insert(0, str(ROOT))


def check_dependencies() -> bool:
    """Verify that required dependencies are installed."""
    settings_path = ROOT / "config" / "settings.json"
    if not settings_path.exists():
        print("[build] settings.json not found, using default target profile.")
        profile = "target"
    else:
        with settings_path.open("r", encoding="utf-8") as f:
            settings = json.load(f)
        profile = settings.get("active_profile", "target")
    
    config_path = ROOT / "config" / f"dependencies_{profile}.json"
    if not config_path.exists():
        print(f"[build] Warning: {config_path.name} not found.")
        return False
    
    with config_path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    
    deps = data.get("dependencies", {})
    print(f"[build] Checking {profile} dependencies...")
    
    all_installed = True
    for package in deps:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "show", package],
            capture_output=True,
            check=False,
        )
        if result.returncode == 0:
            print(f" ✓ {package}")
        else:
            print(f" ✗ {package} (not installed)")
            all_installed = False
    
    return all_installed


def check_imports() -> bool:
    """Verify that core app modules can be imported."""
    print("[build] Checking core imports...")
    
    try:
        import app.data_processing  # noqa: F401
        print(" ✓ app.data_processing")
    except ImportError as e:
        print(f" ✗ app.data_processing: {e}")
        return False
    
    try:
        import app.report  # noqa: F401
        print(" ✓ app.report")
    except ImportError as e:
        print(f" ✗ app.report: {e}")
        return False
    
    return True


def main() -> int:
    print("[build] Starting build validation...")
    
    deps_ok = check_dependencies()
    imports_ok = check_imports()
    
    if deps_ok and imports_ok:
        print("[build] Build validation passed.")
        return 0
    else:
        print("[build] Build validation failed.")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
