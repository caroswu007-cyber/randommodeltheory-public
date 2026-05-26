"""
CLC (Counterfactual Luck Contribution) — v0.1 multiplicative estimator.

Maps to `01_theory/变量字典_v0.3.md` §7.1 (simplified MVP before full leave-one-out resim).

For each agent, track product of lucky wealth multipliers during the run. Counterfactual
wealth without those lucky boosts: W_cf = W_obs / luck_mult_product. Then:

    CLC_i = (W_obs - W_cf) / W_obs  in [0, 1)

This is deterministic, cheap, and reproducible — suitable for Gate 2 exploration before
full event-resimulation CLC (M5–M6).
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from src.pluchino_baseline import PluchinoBaselineModel, PluchinoParams, TalentWealthAgent


def clc_from_luck_multiplier(wealth: float, luck_mult_product: float) -> float:
    """CLC using multiplicative removal of recorded lucky boosts."""
    if wealth <= 0.0 or luck_mult_product <= 1.0:
        return 0.0
    w_cf = wealth / luck_mult_product
    w_cf = max(w_cf, 0.0)
    return float((wealth - w_cf) / wealth)


def _sorted_agents(model: PluchinoBaselineModel) -> list[TalentWealthAgent]:
    agents = [a for a in model.agents if isinstance(a, TalentWealthAgent)]
    agents.sort(key=lambda a: a.unique_id)
    return agents


def wealth_and_clc_arrays(model: PluchinoBaselineModel) -> tuple[np.ndarray, np.ndarray]:
    agents = _sorted_agents(model)
    w = np.array([a.wealth for a in agents], dtype=float)
    c = np.array([clc_from_luck_multiplier(a.wealth, a.luck_mult_product) for a in agents], dtype=float)
    return w, c


@dataclass
class CLCRunStats:
    seed: int
    gini: float
    mean_clc_pop: float
    mean_clc_top1pct: float
    top1_over_pop: float


def clc_stats_for_model(model: PluchinoBaselineModel, seed: int) -> CLCRunStats:
    from src.metrics import gini_coefficient

    w, c = wealth_and_clc_arrays(model)
    n = w.size
    k = max(1, n // 100)
    top_idx = np.argsort(w)[-k:]
    mean_pop = float(np.mean(c))
    mean_top = float(np.mean(c[top_idx]))
    ratio = mean_top / mean_pop if mean_pop > 1e-12 else float("nan")
    return CLCRunStats(
        seed=seed,
        gini=float(gini_coefficient(w)),
        mean_clc_pop=mean_pop,
        mean_clc_top1pct=mean_top,
        top1_over_pop=ratio,
    )


def run_and_clc_stats(params: PluchinoParams, seed: int) -> CLCRunStats:
    model = PluchinoBaselineModel(params=params, rng=seed)
    model.run()
    return clc_stats_for_model(model, seed)
