"""Build verification script for metrics-dashboard-dep-upgrade.

This script verifies that the project dependencies are correctly installed
and the app can be imported without errors.
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def verify_imports() -> bool:
    """Try to import the main app modules."""
    import sys
    # Add the parent directory to sys.path
    root = ROOT.parent if ROOT.name == "scripts" else ROOT
    if str(root) not in sys.path:
        sys.path.insert(0, str(root))

    try:
        import app
        print("[build] Successfully imported app module.")
        return True
    except ImportError as e:
        print(f"[build] Failed to import app: {e}")
        return False


def verify_dependencies() -> bool:
    """Check if key dependencies are available."""
    deps = ["pandas", "rich"]
    for dep in deps:
        try:
            __import__(dep)
            print(f"[build] {dep} is available.")
        except ImportError:
            print(f"[build] {dep} is not available.")
            return False
    return True


def main() -> int:
    print("[build] Verifying project setup...")

    if not verify_dependencies():
        print("[build] Dependency verification failed.")
        return 1

    if not verify_imports():
        print("[build] Import verification failed.")
        return 1

    print("[build] Project build verification successful.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
