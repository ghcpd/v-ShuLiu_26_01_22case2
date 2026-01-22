"""Simple text report formatting for dep_upgrade_case_001.

The exact string format is considered part of the externally observable
behavior for this kata. Dependency-upgrade work must not change the
final text that is produced for the same statistics input.
"""

from __future__ import annotations

from typing import Mapping


def format_report(stats: Mapping[str, float]) -> str:
    lines = [
        "Metrics summary",
        "--------------",
        f"count: {int(stats.get('count', 0))}",
        f"mean: {stats.get('mean')}",
        f"min: {stats.get('min')}",
        f"max: {stats.get('max')}",
    ]
    return "\n".join(lines) + "\n"
