"""Naive upgrade check script for dep_upgrade_case_001.

This script tries to answer the question "are we on the target
dependency set?" but in a very brittle way that only looks at one
requirements file and ignores config/dependencies_target.json.

Solvers are expected to replace or refactor this logic into a
reliable upgrade check as part of the exercise.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


from .install_deps import read_config


def check_upgrade(target_cfg: str | Path, req_file: str | Path) -> bool:
    target = read_config(target_cfg)
    req = Path(req_file)
    if not req.exists():
        print("[check] requirements.txt not found; assuming legacy environment.")
        return False

    text = req.read_text(encoding="utf-8")
    # Simple check: all target dependency specs must be visible in the requirements text
    for name, spec in target.items():
        token = f"{name}{spec}"
        if token not in text:
            print(f"[check] Missing or mismatched token in requirements.txt: {token}")
            return False
    print("[check] requirements.txt matches target configuration (best-effort check).")
    return True


def main() -> int:
    target_cfg = ROOT / "config" / "dependencies_target.json"
    req = ROOT / "requirements.txt"
    ok = check_upgrade(target_cfg, req)
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
