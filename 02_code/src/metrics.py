"""Inequality and distribution metrics for RSM."""

from __future__ import annotations

import numpy as np


def gini_coefficient(wealth: np.ndarray) -> float:
    """Gini for non-negative 1-D array. Returns 0 for all-equal; NaN if invalid."""
    x = np.sort(np.asarray(wealth, dtype=float).ravel())
    n = x.size
    if n == 0:
        return float("nan")
    if np.any(x < 0):
        return float("nan")
    if np.allclose(x, x[0]):
        return 0.0
    cumulative = np.cumsum(x)
    return float((n + 1 - 2.0 * np.sum(cumulative) / cumulative[-1]) / n)


def sample_talent_pluchino(rng: np.random.Generator, mu: float = 0.6, sigma: float = 0.1) -> float:
    """Truncated Normal ~ N(mu, sigma) clipped to [0, 1]."""
    t = float(rng.normal(mu, sigma))
    return max(0.0, min(1.0, t))
