"""Shared helpers for writing runs/*.md experiment reports."""

from __future__ import annotations

from datetime import datetime, timezone

import numpy as np


def report_timestamp() -> str:
    """UTC timestamp for report headers (locale-independent)."""
    return datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")


def mean_std(x: list[float] | np.ndarray) -> tuple[float, float]:
    arr = np.asarray(x, dtype=float)
    return float(arr.mean()), float(arr.std(ddof=0))
