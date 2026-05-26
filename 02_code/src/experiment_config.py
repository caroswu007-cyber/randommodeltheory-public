"""
Canonical experiment presets for reproducible RSM reports.

All contrast scripts should import from here so runs/*.md stay comparable.
"""

from __future__ import annotations

from dataclasses import dataclass

from src.pluchino_baseline import PluchinoParams


# Baseline replication preset (Pluchino only; macro/network off)
GATE1_N_AGENTS = 1000
GATE1_N_STEPS = 80
GATE1_LAMBDA = 0.05
GATE1_RUNS = 100
GATE1_START_SEED = 0

# Module ablations (faster; macro/network contrasts)
ABLATION_N_AGENTS = 500
ABLATION_N_STEPS = 60
ABLATION_RUNS = 30
ABLATION_SEED_OFFSET = 10_000  # paired with-macro / with-network vs baseline arm


@dataclass(frozen=True)
class ExperimentPreset:
    name: str
    runs: int
    start_seed: int
    seed_offset: int
    params: PluchinoParams


def gate1_params() -> PluchinoParams:
    return PluchinoParams(
        n_agents=GATE1_N_AGENTS,
        n_steps=GATE1_N_STEPS,
        lambda_event=GATE1_LAMBDA,
        enable_macro=False,
        enable_network=False,
    )


def ablation_baseline(macro: bool = False, network: bool = False) -> PluchinoParams:
    return PluchinoParams(
        n_agents=ABLATION_N_AGENTS,
        n_steps=ABLATION_N_STEPS,
        enable_macro=macro,
        enable_network=network,
    )
