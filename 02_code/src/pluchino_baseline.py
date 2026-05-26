"""
Pluchino et al. (2018) minimal baseline + v0.2 Macro + v0.3 Network extensions — maps to `01_theory/变量字典_v0.3.md` §9.

v0.1: no spatial heterogeneity (global p_lucky=0.5), no macro state, no network.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np
from mesa import Agent, Model

from src.metrics import gini_coefficient, sample_talent_pluchino
from src.macro_state import MacroState, MacroParams
from src.network import RSNetwork, NetworkParams


@dataclass(frozen=True)
class PluchinoParams:
    n_agents: int = 1000
    n_steps: int = 80
    w_init: float = 10.0
    talent_mu: float = 0.6
    talent_sigma: float = 0.1
    lambda_event: float = 0.05
    p_lucky: float = 0.5
    gain_lucky: float = 1.0  # wealth *= (1 + gain) => double
    loss_unlucky: float = 0.5  # wealth *= (1 - loss) => half
    enable_macro: bool = False  # v0.2: enable MacroState (TECH_BOOM / CRISIS)
    enable_network: bool = False  # v0.3: enable RSNetwork (preferential attachment + homophily)


class TalentWealthAgent(Agent):
    """Agent with static talent and wealth (capital)."""

    def __init__(self, model: Model, talent: float, wealth: float) -> None:
        super().__init__(model)
        self.talent = talent
        self.wealth = wealth
        self.network_boost = 0.0  # accumulated from lucky neighbors
        self.luck_mult_product = 1.0  # product of (1+gain) per successful lucky hit (CLC v0.1)

    def step(self) -> None:
        m = self.model
        if not isinstance(m, PluchinoBaselineModel):
            return
        rng = m.rng
        p = m.params

        intensity = m.macro_state.get_intensity_multiplier() if m.macro_state else 1.0
        lucky_mod = m.macro_state.get_lucky_modifier() if m.macro_state else 1.0

        effective_lambda = p.lambda_event * intensity + self.network_boost

        if rng.random() >= effective_lambda:
            self.network_boost *= 0.95  # decay boost
            return
        if rng.random() < p.p_lucky * lucky_mod:
            if rng.random() < self.talent:
                mult = 1.0 + p.gain_lucky
                self.wealth *= mult
                self.luck_mult_product *= mult
        else:
            self.wealth *= 1.0 - p.loss_unlucky
        self.wealth = max(self.wealth, 1e-12)
        self.network_boost *= 0.95  # decay boost after use


class PluchinoBaselineModel(Model):
    """Gate-1 baseline: reproduce stylized 'talent vs luck' dynamics."""

    def __init__(self, params: PluchinoParams | None = None, rng: int | None = None) -> None:
        super().__init__(rng=rng if rng is not None else None)
        self.params = params or PluchinoParams()
        self.macro_state = MacroState() if self.params.enable_macro else None
        self.network = RSNetwork(self.params.n_agents, NetworkParams(enable_network=self.params.enable_network)) if self.params.enable_network else None
        p = self.params
        for _ in range(p.n_agents):
            t = sample_talent_pluchino(self.rng, p.talent_mu, p.talent_sigma)
            TalentWealthAgent(self, t, float(p.w_init))

    def step(self) -> None:
        if self.macro_state:
            self.macro_state.step()

        # Network feedback: lucky agents this step boost neighbors' event probability
        lucky_this_step = []
        agents = list(self.agents)
        self.random.shuffle(agents)
        for a in agents:
            old_wealth = a.wealth
            a.step()
            if a.wealth > old_wealth * 1.5:  # detected lucky doubling
                lucky_this_step.append(a.unique_id)

        if self.network and lucky_this_step:
            self.network.step(lucky_this_step)
            # Apply feedback to all agents for next step (simple additive boost to effective lambda)
            for a in self.agents:
                if a.unique_id in self.network.last_feedback:
                    a.network_boost = self.network.last_feedback.get(a.unique_id, 0.0)
                else:
                    a.network_boost = 0.0

        # Note: Mesa 3.5+ replaces public model.step with _wrapped_step; your
        # subclass method becomes _user_step and is invoked from _do_step, which
        # already increments model.steps. Do not increment steps here.

    def wealth_array(self) -> np.ndarray:
        return np.array([a.wealth for a in self.agents], dtype=float)

    def talent_array(self) -> np.ndarray:
        return np.array([a.talent for a in self.agents], dtype=float)

    def run(self, n_steps: int | None = None) -> None:
        n = n_steps if n_steps is not None else self.params.n_steps
        for _ in range(n):
            self.step()

    def summary(self) -> dict[str, float]:
        w = self.wealth_array()
        t = self.talent_array()
        top_idx = np.argsort(w)[-max(1, self.params.n_agents // 100) :]
        macro_str = str(self.macro_state) if self.macro_state else "NO_MACRO"
        network_str = str(self.network) if self.network else "NO_NETWORK"
        return {
            "gini": gini_coefficient(w),
            "mean_wealth": float(np.mean(w)),
            "mean_talent_pop": float(np.mean(t)),
            "mean_talent_top1pct": float(np.mean(t[top_idx])),
            "max_wealth": float(np.max(w)),
            "macro_state": macro_str,
            "network": network_str,
        }


def run_single(seed: int, params: PluchinoParams | None = None) -> dict[str, float]:
    p = params or PluchinoParams()
    model = PluchinoBaselineModel(params=p, rng=seed)
    model.run()
    out = model.summary()
    out["seed"] = float(seed)
    return out
