"""metrics-dashboard-dep-upgrade demo app.

A tiny numeric analytics module used as the business layer for this
dependency-upgrade exercise. The solving model MUST NOT change the
observable behavior of the public functions in this package.
"""

from .data_processing import load_numbers, compute_statistics
from .report import format_report

__all__ = ["load_numbers", "compute_statistics", "format_report"]
