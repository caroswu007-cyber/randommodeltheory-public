"""
Generate paper figures into 03_paper/figures/.

Run from 02_code/:
  .venv\\Scripts\\python.exe scripts/generate_paper_figures.py
  .venv\\Scripts\\python.exe scripts/generate_paper_figures.py --quick
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

# Allow imports from 02_code/src
_ROOT = Path(__file__).resolve().parent.parent
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from src.batch_gate1 import analyze_one  # noqa: E402
from src.clc import wealth_and_clc_arrays  # noqa: E402
from src.experiment_config import (  # noqa: E402
    ABLATION_N_AGENTS,
    ABLATION_N_STEPS,
    GATE1_RUNS,
    ablation_baseline,
    gate1_params,
)
from src.macro_state import MacroStateType  # noqa: E402
from src.metrics import gini_coefficient  # noqa: E402
from src.pluchino_baseline import PluchinoBaselineModel  # noqa: E402

FIG_DIR = _ROOT.parent / "03_paper" / "figures"
DATA_DIR = FIG_DIR / "data"


def _ensure_dirs() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def fig1_gini_distribution(n_runs: int) -> None:
    """Histogram of Gini across baseline replication runs."""
    params = gate1_params()
    ginis = []
    for seed in range(n_runs):
        rec = analyze_one(seed, params)
        ginis.append(rec.gini)
    ginis_arr = np.array(ginis)
    np.savetxt(DATA_DIR / "fig1_gate1_ginis.csv", ginis_arr, delimiter=",", header="gini", comments="")

    fig, ax = plt.subplots(figsize=(6, 4))
    ax.hist(ginis_arr, bins=20, color="#4C72B0", edgecolor="white", alpha=0.9)
    ax.axvline(0.6, color="#C44E52", linestyle="--", linewidth=1.2, label="Gini = 0.6 (lower band)")
    ax.axvline(0.85, color="#C44E52", linestyle=":", linewidth=1.2, label="Gini = 0.85 (upper band)")
    ax.axvline(ginis_arr.mean(), color="#55A868", linestyle="-", linewidth=2, label=f"Mean = {ginis_arr.mean():.3f}")
    ax.set_xlabel("Gini coefficient (terminal wealth)")
    ax.set_ylabel("Count of runs")
    ax.set_title(f"Baseline Gini distribution (N={params.n_agents}, T={params.n_steps}, {n_runs} runs)")
    ax.legend(fontsize=8)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig1_gini_histogram.{ext}", dpi=150)
    plt.close(fig)
    print(f"Fig 1 -> {FIG_DIR / 'fig1_gini_histogram.png'}")


def _decile_mean_clc(model: PluchinoBaselineModel) -> tuple[np.ndarray, np.ndarray]:
    w, c = wealth_and_clc_arrays(model)
    order = np.argsort(w)
    w_sorted = w[order]
    c_sorted = c[order]
    n = w.size
    edges = np.linspace(0, n, 11, dtype=int)
    means = []
    for i in range(10):
        sl = slice(edges[i], edges[i + 1])
        means.append(float(np.mean(c_sorted[sl])) if edges[i + 1] > edges[i] else 0.0)
    labels = np.arange(1, 11)
    return labels, np.array(means)


def fig2_clc_by_decile(seed: int = 0) -> None:
    """Mean CLC by wealth decile: baseline vs macro."""
    p_base = ablation_baseline(macro=False, network=False)
    p_macro = ablation_baseline(macro=True, network=False)

    m_base = PluchinoBaselineModel(params=p_base, rng=seed)
    m_base.run()
    x, y_base = _decile_mean_clc(m_base)

    m_macro = PluchinoBaselineModel(params=p_macro, rng=seed)
    m_macro.run()
    _, y_macro = _decile_mean_clc(m_macro)

    np.savetxt(
        DATA_DIR / "fig2_clc_deciles.csv",
        np.column_stack([x, y_base, y_macro]),
        delimiter=",",
        header="decile,clc_baseline,clc_macro",
        comments="",
    )

    fig, ax = plt.subplots(figsize=(7, 4))
    width = 0.35
    ax.bar(x - width / 2, y_base, width, label="Baseline", color="#4C72B0")
    ax.bar(x + width / 2, y_macro, width, label="+ Macro", color="#DD8452")
    ax.set_xlabel("Wealth decile (1 = poorest, 10 = richest)")
    ax.set_ylabel("Mean CLC (v0.1)")
    ax.set_title(f"CLC by wealth decile (seed={seed}, N={ABLATION_N_AGENTS}, T={ABLATION_N_STEPS})")
    ax.set_xticks(x)
    ax.legend()
    ax.set_ylim(0, 1.05)
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig2_clc_by_decile.{ext}", dpi=150)
    plt.close(fig)
    print(f"Fig 2 -> {FIG_DIR / 'fig2_clc_by_decile.png'}")


def fig3_macro_timeseries(seed: int = 0) -> None:
    """Macro state (numeric) and mean population wealth over time."""
    params = ablation_baseline(macro=True, network=False)
    model = PluchinoBaselineModel(params=params, rng=seed)

    state_code = {
        MacroStateType.NORMAL.value: 0,
        MacroStateType.TECH_BOOM.value: 1,
        MacroStateType.SYSTEMIC_CRISIS.value: 2,
        MacroStateType.RECOVERY.value: 3,
    }

    steps_list: list[int] = []
    states_list: list[int] = []
    mean_w: list[float] = []
    gini_list: list[float] = []

    for t in range(params.n_steps):
        if model.macro_state:
            states_list.append(state_code.get(model.macro_state.current.value, 0))
        else:
            states_list.append(0)
        steps_list.append(t)
        w = model.wealth_array()
        mean_w.append(float(np.mean(w)))
        gini_list.append(float(gini_coefficient(w)))
        model.step()

    arr = np.column_stack([steps_list, states_list, mean_w, gini_list])
    np.savetxt(
        DATA_DIR / "fig3_macro_timeseries.csv",
        arr,
        delimiter=",",
        header="step,state_code,mean_wealth,gini",
        comments="",
    )

    fig, ax1 = plt.subplots(figsize=(8, 4))
    ax2 = ax1.twinx()
    ax1.plot(steps_list, mean_w, color="#4C72B0", label="Mean wealth")
    ax2.step(steps_list, states_list, where="post", color="#C44E52", alpha=0.5, label="Macro state")
    ax1.set_xlabel("Step (year)")
    ax1.set_ylabel("Mean wealth", color="#4C72B0")
    ax2.set_ylabel("Macro code (0=N,1=boom,2=crisis,3=rec)", color="#C44E52")
    ax2.set_yticks([0, 1, 2, 3])
    ax1.set_title(f"Macro regime and mean wealth (seed={seed})")
    fig.tight_layout()
    for ext in ("png", "pdf"):
        fig.savefig(FIG_DIR / f"fig3_macro_timeseries.{ext}", dpi=150)
    plt.close(fig)
    print(f"Fig 3 -> {FIG_DIR / 'fig3_macro_timeseries.png'}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--quick", action="store_true", help="Fig1 with 20 runs only")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    _ensure_dirs()
    n = 20 if args.quick else GATE1_RUNS
    fig1_gini_distribution(n)
    fig2_clc_by_decile(args.seed)
    fig3_macro_timeseries(args.seed)
    print("Done.")


if __name__ == "__main__":
    main()
