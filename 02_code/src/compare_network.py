"""
Network contrast — canonical ablation preset (macro ON for both arms).
"""

from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path

from src.experiment_config import ABLATION_N_AGENTS, ABLATION_N_STEPS, ABLATION_RUNS, ablation_baseline
from src.pluchino_baseline import PluchinoBaselineModel
from src.report_utils import mean_std


def run_network_contrast(runs: int = ABLATION_RUNS, n_agents: int = ABLATION_N_AGENTS, n_steps: int = ABLATION_N_STEPS) -> None:
    params_no = ablation_baseline(macro=True, network=False)
    params_yes = ablation_baseline(macro=True, network=True)

    ginis_no: list[float] = []
    ginis_yes: list[float] = []

    for seed in range(runs):
        m_no = PluchinoBaselineModel(params=params_no, rng=seed)
        m_no.run()
        ginis_no.append(m_no.summary()["gini"])

        m_yes = PluchinoBaselineModel(params=params_yes, rng=seed)
        m_yes.run()
        ginis_yes.append(m_yes.summary()["gini"])

    mean_no, std_no = mean_std(ginis_no)
    mean_yes, std_yes = mean_std(ginis_yes)
    delta = mean_yes - mean_no
    delta_pct = (delta / mean_no * 100) if mean_no > 0 else 0.0

    if delta > 0.01:
        conclusion = "increases inequality (delta > 0.01)"
    elif delta > 0:
        conclusion = "modestly increases inequality"
    else:
        conclusion = "does not increase inequality in this preset (effect weak or negative; do not over-claim)"

    report = f"""# Network contrast (canonical)

**Generated**: {datetime.now().astimezone().strftime('%Y-%m-%d %H:%M %Z')}
**Preset**: N={n_agents}, T={n_steps}, macro=ON, seeds `0..{runs - 1}` (**paired**)
**Reproduce**: `python -m src.compare_network`
**Network params**: `delta_lambda=0.02` (see `src/network.py`)

## Results
| Arm | Mean Gini | Std |
|---|---:|---:|
| No Network | {mean_no:.4f} | {std_no:.4f} |
| With Network | {mean_yes:.4f} | {std_yes:.4f} |

**Delta**: {delta:+.4f} ({delta_pct:+.1f}%)

**Conclusion**: Network module **{conclusion}**. Feedback: `RSNetwork.step` → `network_boost` → `effective_lambda`.
"""

    out_path = Path(__file__).resolve().parent.parent / "runs" / "network_contrast_canonical.md"
    out_path.write_text(report, encoding="utf-8")
    print(report)
    print(f"\nWrote: {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--runs", type=int, default=ABLATION_RUNS)
    parser.add_argument("--agents", type=int, default=ABLATION_N_AGENTS)
    parser.add_argument("--steps", type=int, default=ABLATION_N_STEPS)
    args = parser.parse_args()
    run_network_contrast(args.runs, args.agents, args.steps)
