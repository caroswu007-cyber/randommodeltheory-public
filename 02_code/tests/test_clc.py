"""Tests for CLC v0.1 multiplicative estimator."""

from __future__ import annotations

from src.clc import clc_from_luck_multiplier, run_and_clc_stats
from src.pluchino_baseline import PluchinoParams


def test_clc_zero_without_lucky_hits() -> None:
    assert clc_from_luck_multiplier(100.0, 1.0) == 0.0


def test_clc_one_lucky_double() -> None:
    # W_obs = 20 from one ×2 lucky on W_init=10
    clc = clc_from_luck_multiplier(20.0, 2.0)
    assert 0.49 < clc < 0.51


def test_run_clc_stats_bounded() -> None:
    p = PluchinoParams(n_agents=80, n_steps=25)
    s = run_and_clc_stats(p, seed=99)
    assert 0.0 <= s.mean_clc_pop <= 1.0
    assert 0.0 <= s.mean_clc_top1pct <= 1.0
    assert 0.0 <= s.gini < 1.0
