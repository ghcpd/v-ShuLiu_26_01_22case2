"""Core data loading and statistics logic for dep_upgrade_case_001.

The code here is intentionally simple. It represents the "business
logic" that should remain stable while dependencies, scripts, and
configuration around it are upgraded and cleaned up.
"""

from __future__ import annotations

from pathlib import Path
from typing import Iterable, List


def load_numbers(path: str | Path) -> List[float]:
    """Load one float per line from a UTF-8 text file.

    Empty lines and comments starting with '#' are ignored. If the file
    does not exist, a small deterministic default dataset is returned so
    that the app still works in minimal environments.
    """

    p = Path(path)
    if not p.exists():
        return [10.0, 20.0, 30.0, 40.0]

    numbers: List[float] = []
    with p.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            numbers.append(float(line))
    return numbers


def compute_statistics(values: Iterable[float]) -> dict:
    seq = list(values)
    if not seq:
        return {"count": 0, "mean": 0.0, "min": 0.0, "max": 0.0}
    return {
        "count": len(seq),
        "mean": sum(seq) / float(len(seq)),
        "min": min(seq),
        "max": max(seq),
    }
