"""Build/verification script for dep_upgrade_case_001.

This script verifies that the project environment is properly set up
with target dependencies and runs a quick sanity check on the app.
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_DIR = ROOT / "config"

# Add ROOT to Python path so imports work from subprocess calls
sys.path.insert(0, str(ROOT))


def verify_imports() -> bool:
    """Verify that required packages can be imported."""
    try:
        import pandas  # noqa: F401
        import rich  # noqa: F401
        return True
    except ImportError as e:
        print(f"[build] Import error: {e}", file=sys.stderr)
        return False


def run_app_sanity_check() -> bool:
    """Quick sanity check of the app with default data."""
    try:
        from app.data_processing import load_numbers, compute_statistics
        from app.report import format_report

        # Load default data
        numbers = load_numbers("/nonexistent/file.txt")
        stats = compute_statistics(numbers)
        report = format_report(stats)

        # Verify output
        if "Metrics summary" not in report:
            print("[build] ERROR: Report does not contain expected format", file=sys.stderr)
            return False

        if stats["count"] != 4 or stats["mean"] != 25.0:
            print(f"[build] ERROR: Unexpected stats: {stats}", file=sys.stderr)
            return False

        print("[build] ✓ App sanity check passed")
        return True
    except Exception as e:
        print(f"[build] ERROR during app check: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        return False


def show_target_deps() -> None:
    """Display the target dependency set for reference."""
    target_cfg = CONFIG_DIR / "dependencies_target.json"
    if target_cfg.exists():
        with target_cfg.open("r", encoding="utf-8") as f:
            data = json.load(f)
        print("[build] Target dependencies:")
        print(f"  Python: {data.get('python')}")
        for key, deps in data.items():
            if key not in ("description", "python") and deps:
                print(f"  {key.title()}:")
                for name, spec in deps.items():
                    print(f"    - {name}{spec}")


def main() -> int:
    """Run build verification steps."""
    print("=" * 70)
    print("Build Verification for metrics-dashboard-dep-upgrade")
    print("=" * 70)
    print()

    # Show target configuration
    show_target_deps()
    print()

    # Verify imports
    print("[build] Verifying imports...")
    if not verify_imports():
        print("[build] FAILED: Required packages not installed", file=sys.stderr)
        print(f"        Install with: {sys.executable} -m pip install -r {ROOT / 'requirements-dev.txt'}")
        return 1
    print("[build] ✓ All required packages available")
    print()

    # Run sanity check
    print("[build] Running app sanity check...")
    if not run_app_sanity_check():
        print("[build] FAILED: App sanity check failed", file=sys.stderr)
        return 1
    print()

    # Run tests
    print("[build] Running tests...")
    test_script = ROOT / "run_tests.py"
    result = subprocess.run(
        [sys.executable, str(test_script)],
        cwd=str(ROOT),
        capture_output=False,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        print("[build] FAILED: Tests did not pass", file=sys.stderr)
        return 1
    print()

    print("=" * 70)
    print("[build] ✓ BUILD VERIFICATION PASSED")
    print("=" * 70)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
