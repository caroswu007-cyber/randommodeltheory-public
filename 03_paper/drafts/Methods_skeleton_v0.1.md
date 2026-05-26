# Methods Skeleton v0.1 (English)

**Project**: Random Society Model (RSM)  
**Target**: JASSS  
**Data source**: `02_code/runs/*_canonical.md` (2026-05-26)  
**Status**: Skeleton — expand to full Methods after Gate 2 peer pre-review.

---

## 2.1 Model overview (ODD-style)

We implement an agent-based model extending Pluchino et al. (2018). Each agent \(i\) has fixed talent \(T_i \sim \mathcal{N}(0.6, 0.1)\) truncated to \([0,1]\), and wealth \(W_i(t)\). Time is discrete; one step = one year; default horizon \(T_{\max}=80\).

**Scheduling**: Each step, agents are activated in random order. For each agent, an event occurs with probability \(\lambda_i(t)\). If the event is "lucky," wealth multiplies by \((1+g_L)\) only if a uniform draw \(U < T_i\); if "unlucky," wealth multiplies by \((1-g_U)\). Defaults: \(\lambda_0=0.05\), \(g_L=1\), \(g_U=0.5\), \(W_i(0)=10\), \(N=1000\).

**Optional modules** (ablation):
- **Macro state** \(M(t) \in \{\text{NORMAL, TECH\_BOOM, SYSTEMIC\_CRISIS, RECOVERY}\}\): scales event intensity and lucky probability (see `macro_state.py` and variable dictionary §5).
- **Network** \(N(t)\): Barabási–Albert initialization; lucky neighbors increase \(\lambda_i\) via `network_boost` (see `network.py`).

Full formal definitions: repository `01_theory/变量字典_v0.3.md`.

---

## 2.2 Counterfactual Luck Contribution (CLC) — v0.1

For agent \(i\), we track the product of successful lucky multipliers \(\prod_k (1+g_L)\). Counterfactual wealth without lucky boosts:

\[
W_i^{cf} = W_i^{obs} / \text{luck\_mult\_product}_i
\]

\[
CLC_i = \frac{W_i^{obs} - W_i^{cf}}{W_i^{obs}} \in [0,1)
\]

We report mean CLC over all agents and over the top 1% by terminal wealth. **Limitation**: v0.1 is multiplicative removal of recorded lucky hits, not full leave-one-out re-simulation (planned upgrade).

Implementation: `02_code/src/clc.py`.

---

## 2.3 Simulation experiments

| Experiment | \(N\) | \(T\) | Runs | Seeds | Modules |
|------------|------|------|------|-------|---------|
| Gate 1 replication | 1000 | 80 | 100 | 0–99 | baseline only |
| Macro ablation | 500 | 60 | 30 | 0–29 paired | off vs on |
| Network ablation | 500 | 60 | 30 | 0–29 paired | macro on; network off vs on |
| CLC contrast | 500 | 60 | 30 | 0–29 paired | baseline / macro / macro+network |

Reproduce from `02_code/`:

```bash
python -m src.run_canonical_experiments
```

Parameters fixed in `src/experiment_config.py`.

---

## 2.4 Outcome metrics

- **Gini** of \(\{W_i(T)\}\).
- **Talent test** (Gate 1): Welch two-sample test, top 1% wealth vs rest; report fraction of runs with \(p>0.05\).
- **CLC** (population mean, top 1% mean, ratio top1%/population).
- **Paired tests** (ablation): per-seed paired \(t\)-tests between arms (`compare_clc.py`).

---

## 2.5 Results preview (canonical, for cross-check only)

*Replace with formal Results section; numbers must match `runs/*_canonical.md`.*

| Result | Value |
|--------|-------|
| Gate 1 mean Gini | 0.6118 |
| Macro Δ Gini (`compare_macro`) | +0.0368 |
| Macro Δ Gini (CLC pipeline, paired) | +0.0440 (p<0.001) |
| Baseline mean CLC (top 1%) | 0.9209 |
| Macro mean CLC (population) | 0.4277 |
| Δ CLC pop (paired vs baseline) | +0.0645 (p<0.001) |
| Network Δ Gini (macro on) | +0.0048 (+0.8%) |

---

## 2.6 Software and reproducibility

- Python 3.12, Mesa 3.5, NumPy, SciPy, NetworkX.
- Repository: https://github.com/caroswu007-cyber/randommodeltheory-public
- Tests: `pytest tests/` from `02_code/`.

---

## References (placeholder)

- Pluchino, A., et al. (2018). Talent vs Luck. *Advances in Complex Systems*.
- Grimm, V., et al. (2010). ODD protocol. *Ecological Modelling*.

*BibTeX to be added in `03_paper/references/core.bib`.*
