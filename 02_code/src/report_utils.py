"""Shared helpers for writing runs/*.md experiment reports."""

from __future__ import annotations

import numpy as np


def mean_std(x: list[float] | np.ndarray) -> tuple[float, float]:
    arr = np.asarray(x, dtype=float)
    return float(arr.mean()), float(arr.std(ddof=0))
