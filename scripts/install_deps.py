"""Modern dependency installer utilities.

Provides programmatic helpers for generating install commands or
requirements contents from JSON configuration files under config/.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Iterable, List


def read_config(cfg_path: str | Path) -> Dict[str, str]:
    cfg = Path(cfg_path)
    if not cfg.exists():
        raise FileNotFoundError(f"config not found: {cfg}")
    data = json.loads(cfg.read_text(encoding="utf-8"))
    return data.get("dependencies", {})


def generate_install_command(deps: Dict[str, str]) -> List[str]:
    parts = ["pip", "install"]
    for name, spec in deps.items():
        parts.append(f"{name}{spec}")
    return parts


def generate_requirements_lines(deps: Dict[str, str]) -> Iterable[str]:
    for name, spec in deps.items():
        yield f"{name}{spec}\n"


def write_requirements_from_config(cfg_path: str | Path, out_path: str | Path) -> None:
    deps = read_config(cfg_path)
    out = Path(out_path)
    out.write_text("".join(generate_requirements_lines(deps)), encoding="utf-8")


def main(cfg_path: str | None = None, out_path: str | None = None) -> int:
    root = Path(__file__).resolve().parents[1]
    cfg = Path(cfg_path) if cfg_path else root / "config" / "dependencies_target.json"
    out = Path(out_path) if out_path else root / "requirements.txt"
    try:
        write_requirements_from_config(cfg, out)
    except Exception as exc:  # pragma: no cover - IO errors are environment specific
        print(f"[install] error: {exc}")
        return 1
    print(f"[install] Wrote requirements to {out}")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
