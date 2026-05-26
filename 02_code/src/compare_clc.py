"""
CLC contrast: baseline vs macro vs macro+network (canonical ablation preset).

Uses CLC v0.1 multiplicative estimator (see src/clc.py).
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

import numpy as np
from scipy import stats

from src.clc import run_and_clc_stats
from src.experiment_config import ABLATION_N_AGENTS, ABLATION_N_STEPS, ABLATION_RUNS, ablation_baseline
from src.report_utils import mean_std


def _paired_p(a: list[float], b: list[float]) -> float:
    if len(a) != len(b) or len(a) < 2:
        return float("nan")
    tt = stats.ttest_rel(np.asarray(a), np.asarray(b))
    return float(tt.pvalue)


def run_clc_contrast(runs: int = ABLATION_RUNS) -> Path:
    arms = [
        ("baseline_v01", ablation_baseline(macro=False, network=False)),
        ("macro_only", ablation_baseline(macro=True, network=False)),
        ("macro_network", ablation_baseline(macro=True, network=True)),
    ]

    per_arm: dict[str, dict[str, list[float]]] = {}
    for name, params in arms:
        per_arm[name] = {"gini": [], "clc_pop": [], "clc_top": [], "ratio": []}
        for seed in range(runs):
            s = run_and_clc_stats(params, seed)
            per_arm[name]["gini"].append(s.gini)
            per_arm[name]["clc_pop"].append(s.mean_clc_pop)
            per_arm[name]["clc_top"].append(s.mean_clc_top1pct)
            per_arm[name]["ratio"].append(s.top1_over_pop)

    lines = [
        "# CLC Contrast Report (v0.1 multiplicative estimator)",
        "",
        f"**Generated**: {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M %Z')}",
        f"**Preset**: N={ABLATION_N_AGENTS}, T={ABLATION_N_STEPS}, seeds `0..{runs - 1}` (paired across arms)",
        f"**Estimator**: `CLC_i = (W_obs - W_obs/luck_mult_product) / W_obs` — see `src/clc.py`",
        "",
        "| Arm | Mean Gini | Mean CLC (pop) | Mean CLC (top 1%) | Top1%/Pop |",
        "|---|---:|---:|---:|---:|",
    ]

    for name, _ in arms:
        d = per_arm[name]
        g_m, g_s = mean_std(d["gini"])
        p_m, _ = mean_std(d["clc_pop"])
        t_m, _ = mean_std(d["clc_top"])
        r_m, _ = mean_std(d["ratio"])
        lines.append(f"| {name} | {g_m:.4f} (std={g_s:.4f}) | {p_m:.4f} | {t_m:.4f} | {r_m:.3f} |")

    b, m = per_arm["baseline_v01"], per_arm["macro_only"]
    lines.extend(
        [
            "",
            "## Paired tests (baseline vs macro_only, per seed)",
            "",
            "| Metric | Mean Δ (macro − baseline) | p-value (paired t) |",
            "|---|---:|---:|",
            f"| Gini | {np.mean(m['gini']) - np.mean(b['gini']):+.4f} | {_paired_p(b['gini'], m['gini']):.4f} |",
            f"| CLC (pop) | {np.mean(m['clc_pop']) - np.mean(b['clc_pop']):+.4f} | {_paired_p(b['clc_pop'], m['clc_pop']):.4f} |",
            f"| CLC (top 1%) | {np.mean(m['clc_top']) - np.mean(b['clc_top']):+.4f} | {_paired_p(b['clc_top'], m['clc_top']):.4f} |",
            "",
            "## Interpretation",
            "",
            "- **Top1%/Pop > 1** means wealthiest 1% rely more on recorded lucky multipliers than the average agent.",
            "- Compare arms: macro raises mean population CLC and Gini in this preset.",
            "- This is **v0.1 CLC**, not full leave-one-out resimulation (planned M5–M6).",
            "",
        ]
    )

    text = "\n".join(lines)
    out = Path(__file__).resolve().parent.parent / "runs" / "clc_contrast_canonical.md"
    out.write_text(text, encoding="utf-8")
    print(f"CLC contrast written to: {out}")
    return out


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=ABLATION_RUNS)
    args = parser.parse_args()
    run_clc_contrast(args.runs)
