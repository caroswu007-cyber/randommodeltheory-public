# Appendix A — ODD Protocol (draft v0.1)

**Purpose**: ODD-style overview for the Random Society Model (RSM).  
**Parameters**: `01_theory/variable_dictionary_v0.3.md`, `02_code/src/`, `runs/*_canonical.md`  
**Reference**: Grimm et al. (2010) ODD; Pluchino et al. (2018).

---

## A.1 Purpose and patterns

**Purpose.** Extend Pluchino et al. (2018) to study (1) how macro regime switching affects inequality and (2) how much terminal wealth is associated with recorded lucky multipliers (CLC).

**Patterns.** Baseline: high Gini, weak talent signal at top. Macro on: higher Gini and higher population CLC. Network on (with macro): small incremental Gini effect under canonical parameters.

---

## A.2 Entities, state variables, and scales

| Entity | State variables | Scale |
|--------|-----------------|-------|
| Agent \(i\) | Talent \(T_i \in [0,1]\) (fixed); wealth \(W_i(t)\); optional network degree / neighbors | Micro |
| System | Macro state \(M(t)\); optional graph \(G(t)\) | Macro / meso |
| Time | Discrete steps; 1 step = 1 year; horizon \(T_{\max}\) | — |

Default population \(N=1000\), \(T_{\max}=80\) (baseline replication); ablations \(N=500\), \(T_{\max}=60\).

---

## A.3 Process overview and scheduling

Each step:

1. Draw or update macro state \(M(t)\) (if module on).  
2. Shuffle agent activation order.  
3. For each agent: with probability \(\lambda_i(t)\), draw event; if lucky and \(U < T_i\), \(W_i \leftarrow W_i(1+g_L)\) and update luck product; if unlucky, \(W_i \leftarrow W_i(1-g_U)\).  
4. Optional: update network from lucky neighbors (`network.py`).  
5. Record metrics at \(t = T_{\max}\).

**Stochasticity.** Uniform draws for events, luck type, talent filter; macro transitions per `macro_state.py`.

---

## A.4 Design concepts

- **Talent as filter**: luck opportunities require \(U < T_i\) to convert to wealth growth.  
- **Multiplicative dynamics**: compound luck/unluck → fat tails.  
- **Macro regimes**: scale \(\lambda\) and \(p_{\text{lucky}}\) (boom vs crisis).  
- **CLC v0.1**: counterfactual wealth without recorded lucky products.  
- **Cumulative advantage (network)**: lucky neighbors increase \(\lambda_i\) by `delta_lambda`.

---

## A.5 Initialization

- \(T_i \sim \mathcal{N}(0.6, 0.1)\) truncated to \([0,1]\).  
- \(W_i(0) = 10\).  
- Network: Barabási–Albert, \(m=2\) (if module on).  
- Macro: NORMAL or per config.  
- Seeds fixed in `experiment_config.py` for reproducibility.

---

## A.6 Input data

No empirical input in v0.1; parameters documented in variable dictionary and `experiment_config.py`.

---

## A.7 Submodels

### Baseline event (`pluchino_baseline.py`)

- \(\lambda_0 = 0.05\), \(g_L = 1\), \(g_U = 0.5\), \(p_{\text{lucky}} = 0.5\) (baseline arm).

### Macro (`macro_state.py`)

States: NORMAL, TECH_BOOM, SYSTEMIC_CRISIS, RECOVERY. Semi-Markov transition matrix in dictionary §5. Scales \(\lambda\) and \(p_{\text{lucky}}\).

### Network (`network.py`)

`delta_lambda = 0.02` per successful lucky neighbor (canonical).

### CLC (`clc.py`)

\(\text{luck\_mult\_product}_i = \prod (1+g_L)\) over successful lucky hits; \(W_i^{cf} = W_i^{obs}/\text{luck\_mult\_product}_i\); \(\text{CLC}_i = (W_i^{obs}-W_i^{cf})/W_i^{obs}\).

---

## A.8 Experiments (canonical)

| ID | \(N\) | \(T\) | Runs | Modules |
|----|------|------|------|---------|
| Baseline replication | 1000 | 80 | 100 | baseline |
| Macro ablation | 500 | 60 | 30 paired | off vs macro |
| Network ablation | 500 | 60 | 30 paired | macro; net off vs on |
| CLC contrast | 500 | 60 | 30 paired | baseline / macro / macro+net |

Reproduce: `cd 02_code && python -m src.run_canonical_experiments`

---

## A.9 Verification and validation

- **Verification**: unit tests `tests/test_pluchino_smoke.py`, `tests/test_clc.py`; paired \(t\)-tests in compare scripts.  
- **Validation (pattern-level)**: baseline mean Gini 0.6118 vs Pluchino-style high inequality; macro increases Gini as hypothesized.  
- **Not claimed**: country-year Gini fit; post-transition oligarch-style paths; Japan low-growth stationary state.

---

## A.10 Implementation

- Language: Python 3.12  
- Framework: Mesa 3.5  
- Repo: https://github.com/caroswu007-cyber/randommodeltheory-public  
- Reference numbers: `02_code/runs/gate1_canonical.md`, `macro_contrast_canonical.md`, `clc_contrast_canonical.md`
