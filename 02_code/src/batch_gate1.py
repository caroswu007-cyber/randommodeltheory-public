"""
Baseline replication batch (canonical preset from experiment_config).

Checks (see variable_dictionary_v0.3.md):
  - Gini in [0.6, 0.85] (stylized Pluchino band)
  - Top 1% by wealth: mean talent not significantly above rest (Welch t-test p > 0.05 per run)

CLI:
  python -m src.batch_gate1
  python -m src.batch_gate1 --runs 20 --start-seed 0
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy import stats

from src.experiment_config import (
    GATE1_N_AGENTS,
    GATE1_N_STEPS,
    GATE1_RUNS,
    GATE1_START_SEED,
    gate1_params,
)
from src.metrics import gini_coefficient
from src.pluchino_baseline import PluchinoBaselineModel, PluchinoParams


@dataclass
class Gate1RunRecord:
    seed: int
    gini: float
    mean_talent_top: float
    mean_talent_rest: float
    pvalue_top_vs_rest: float
    pass_gini_band: bool
    pass_talent_ns: bool


def analyze_one(seed: int, params: PluchinoParams) -> Gate1RunRecord:
    model = PluchinoBaselineModel(params=params, rng=seed)
    model.run()
    t = model.talent_array()
    w = model.wealth_array()
    g = gini_coefficient(w)
    n = t.size
    k = max(1, n // 100)
    top_idx = np.argsort(w)[-k:]
    rest_mask = np.ones(n, dtype=bool)
    rest_mask[top_idx] = False
    t_top = t[top_idx]
    t_rest = t[rest_mask]
    tt = stats.ttest_ind(t_top, t_rest, equal_var=False, alternative="two-sided")
    pval = float(tt.pvalue)
    return Gate1RunRecord(
        seed=seed,
        gini=float(g),
        mean_talent_top=float(np.mean(t_top)),
        mean_talent_rest=float(np.mean(t_rest)),
        pvalue_top_vs_rest=pval,
        pass_gini_band=0.6 <= float(g) <= 0.85,
        pass_talent_ns=pval > 0.05,
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Baseline replication batch (canonical preset)")
    parser.add_argument("--runs", type=int, default=GATE1_RUNS)
    parser.add_argument("--start-seed", type=int, default=GATE1_START_SEED)
    parser.add_argument(
        "--out-md",
        type=str,
        default="",
        help="Report path (default: runs/gate1_canonical.md)",
    )
    args = parser.parse_args()

    params = gate1_params()
    records = [analyze_one(args.start_seed + i, params) for i in range(args.runs)]

    ginis = np.array([r.gini for r in records])
    pvals = np.array([r.pvalue_top_vs_rest for r in records])
    pass_g = float(np.mean([r.pass_gini_band for r in records]))
    pass_t = float(np.mean([r.pass_talent_ns for r in records]))
    pass_both = float(np.mean([r.pass_gini_band and r.pass_talent_ns for r in records]))

    local_now = datetime.now(timezone.utc).astimezone().strftime("%Y-%m-%d %H:%M %Z")
    lines = [
        "# Baseline replication (canonical batch)",
        "",
        f"- **Generated**: {local_now}",
        f"- **Preset**: N={GATE1_N_AGENTS}, T={GATE1_N_STEPS}, λ={params.lambda_event}, "
        f"seeds `{args.start_seed}` … `{args.start_seed + args.runs - 1}` ({args.runs} runs)",
        "- **Code**: `src/pluchino_baseline.py` (macro=OFF, network=OFF)",
        "- **Reproduce**: `python -m src.batch_gate1` from `02_code/`",
        "",
        "## Criteria",
        "",
        "1. Gini ∈ [0.6, 0.85]",
        "2. Top 1% wealth vs rest talent: Welch t-test **p > 0.05**",
        "",
        "## Aggregate",
        "",
        "| Metric | Value |",
        "|---|---|",
        f"| Mean Gini | {ginis.mean():.4f} |",
        f"| Std Gini | {ginis.std():.4f} |",
        f"| Min / Max Gini | {ginis.min():.4f} / {ginis.max():.4f} |",
        f"| Fraction Gini in band | {pass_g:.2%} |",
        f"| Fraction talent p > 0.05 | {pass_t:.2%} |",
        f"| Fraction **both** | {pass_both:.2%} |",
        f"| Mean p-value | {pvals.mean():.4f} |",
        "",
        "## Note",
        "",
        "This file is the reference report for the baseline preset. Older reports with different "
        "`--runs` / `--start-seed` are archival only.",
        "",
    ]
    text = "\n".join(lines)
    print(text)

    out = (
        Path(args.out_md)
        if args.out_md
        else Path(__file__).resolve().parent.parent / "runs" / "gate1_canonical.md"
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"\nWrote: {out}", flush=True)


if __name__ == "__main__":
    main()
