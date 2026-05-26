# Variable dictionary v0.3

Technical reference for the Random Society Model (RSM). Default parameters match `02_code/src/experiment_config.py`.

**Time**: discrete steps \(t = 1,\ldots,T\); one step = one year.  
**Agents**: \(i \in \{1,\ldots,N\}\).

---

## Core state variables

| Symbol | Meaning | Default / range |
|--------|---------|-----------------|
| \(T_i\) | Talent (fixed) | \(\mathcal{N}(0.6, 0.1)\) truncated to \([0,1]\) |
| \(W_i(t)\) | Wealth | \(W_i(0) = 10\) |
| \(\lambda_i(t)\) | Event arrival rate | baseline \(\lambda_0 = 0.05\) |
| \(p_{\text{lucky}}\) | Probability event is lucky | 0.5 (baseline) |
| \(g_L, g_U\) | Lucky / unlucky wealth factors | \(g_L=1\), \(g_U=0.5\) |

**Event rule** (Pluchino-type): each step, with probability \(\lambda_i\), an event occurs. If lucky and \(U < T_i\), \(W_i \leftarrow W_i(1+g_L)\) and the lucky multiplier is recorded for CLC. If unlucky, \(W_i \leftarrow W_i(1-g_U)\). Agents activate in random order each step.

---

## Macro module (`macro_state.py`)

Semi-Markov states \(M(t) \in \{\text{Normal}, \text{TechBoom}, \text{Crisis}, \text{Recovery}\}\) scale \(\lambda\) and \(p_{\text{lucky}}\). Toggle: `enable_macro` in `PluchinoParams`.

---

## Network module (`network.py`)

Optional Barabási–Albert backbone; successful lucky neighbors raise \(\lambda_i\) by `delta_lambda` (default 0.02 in canonical ablations). Toggle: `enable_network`.

---

## CLC v0.1 (`clc.py`)

Let `luck_mult_product` be the product of \((1+g_L)\) over successful lucky hits for agent \(i\).

\[
W_i^{cf} = W_i^{obs} / \text{luck\_mult\_product}_i,\qquad
\text{CLC}_i = (W_i^{obs} - W_i^{cf}) / W_i^{obs}.
\]

This removes recorded lucky boosts without re-simulating the full event path (see paper Discussion for limitations).

---

## Experiment presets

| Preset | \(N\) | \(T\) | Runs | Modules |
|--------|------|------|------|---------|
| Baseline replication | 1000 | 80 | 100 | baseline only |
| Macro contrast | 500 | 60 | 30 paired seeds | macro off vs on |
| Network contrast | 500 | 60 | 30 paired seeds | macro on; network off vs on |
| CLC contrast | 500 | 60 | 30 paired seeds | baseline / macro / macro+network |

Reports: `02_code/runs/*_canonical.md`. Regenerate: `python -m src.run_canonical_experiments`.

---

## Metrics

- **Gini** on \(\{W_i(T)\}\).
- **Top 1% talent test**: Welch test comparing talent in top 1% wealth vs rest.
- **Paired tests** across seeds in ablation scripts.

Baseline replication checks (§9 in the full internal spec): mean Gini in \([0.6, 0.85]\); in many runs, top 1% not significantly more talented (\(p>0.05\)).
