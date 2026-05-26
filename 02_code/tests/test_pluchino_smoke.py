"""Smoke test: Pluchino baseline runs without error."""

from __future__ import annotations

import numpy as np

from src.pluchino_baseline import PluchinoBaselineModel, PluchinoParams, run_single


def test_model_runs_small() -> None:
    p = PluchinoParams(n_agents=50, n_steps=10)
    m = PluchinoBaselineModel(params=p, rng=123)
    m.run()
    assert m.steps == 10
    w = m.wealth_array()
    assert w.shape == (50,)
    assert np.all(np.isfinite(w))
    assert np.all(w > 0)


def test_run_single_returns_gini() -> None:
    p = PluchinoParams(n_agents=100, n_steps=20)
    s = run_single(7, p)
    assert "gini" in s
    assert 0.0 <= s["gini"] < 1.0
