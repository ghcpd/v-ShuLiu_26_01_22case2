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

    # Delegate to modern helper to keep generation logic consistent
    from .install_deps import generate_install_command  # local import

    parts = generate_install_command(deps)
    command = " ".join(parts)

    print("[legacy] Generated install command (outdated, for reference only):")
    print(command)

    # Also show the modern target install command if available
    target_cfg = Path(__file__).resolve().parents[1] / "config" / "dependencies_target.json"
    if target_cfg.exists():
        try:
            from .install_deps import read_config

            tgt = read_config(target_cfg)
            tgt_cmd = " ".join(generate_install_command(tgt))
            print("[hint] Target install command:")
            print(tgt_cmd)
        except Exception:  # pragma: no cover - defensive
            pass


if __name__ == "__main__":
    main()
