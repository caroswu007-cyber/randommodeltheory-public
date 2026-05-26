# Results (draft v0.1)

**Data lock**: `02_code/runs/*_canonical.md` generated 2026-05-26  
**Reproduce**: from `02_code/`, `python -m src.run_canonical_experiments`

---

## 3.1 Baseline replication (Gate 1)

We first verify that the minimalist Pluchino-type baseline (no macro, no network) reproduces stylized inequality and weak talent dominance at the top. Across **100 independent runs** with \(N=1000\), \(T=80\), \(\lambda_0=0.05\), and seeds \(0,\ldots,99\):

| Metric | Value | Source |
|--------|------:|--------|
| Mean Gini | **0.6118** | `gate1_canonical.md` |
| Std Gini | 0.0246 | |
| Fraction of runs with Gini \(\in [0.6, 0.85]\) | **66.0%** | |
| Fraction of runs with Welch \(p>0.05\) (top 1% talent vs rest) | **60.0%** | |
| Fraction satisfying **both** criteria | 41.0% | |
| Mean \(p\)-value (talent test) | 0.1812 | |

**Interpretation.** Mean inequality lies in the stylized band used in the project dictionary (§9). In a majority of runs, the wealthiest 1% do **not** exhibit significantly higher talent than the rest of the population—consistent with Pluchino’s “success is not the most talented” narrative. The baseline is therefore an acceptable anchor for extension experiments.

---

## 3.2 Counterfactual Luck Contribution (CLC v0.1)

We implement CLC as follows (see Methods): track the product of successful lucky wealth multipliers; define \(W^{cf} = W^{obs}/\text{luck\_mult\_product}\); then \(CLC_i = (W^{obs}-W^{cf})/W^{obs}\). This is a **lower-bound stylized counterfactual** that removes recorded lucky boosts but does not re-draw the full stochastic path.

**Ablation preset:** \(N=500\), \(T=60\), **30 paired seeds** (same seed across arms). Table 1 reports arm means.

**Table 1. CLC and Gini by model arm** (`clc_contrast_canonical.md`)

| Arm | Mean Gini | Mean CLC (population) | Mean CLC (top 1%) | Top1% / Pop CLC |
|-----|----------:|----------------------:|------------------:|----------------:|
| Baseline | 0.5442 | 0.3632 | **0.9209** | **2.542** |
| + Macro | 0.5882 | 0.4277 | **0.9401** | 2.218 |
| + Macro + Network | 0.6013 | 0.4341 | **0.9393** | 2.179 |

**RQ1.** Under baseline parameters, the mean CLC among the top 1% by terminal wealth is approximately **0.92**: roughly ninety percent of elite terminal wealth is associated with the multiplicative lucky path as recorded in the simulation. The population mean CLC is **0.36**, so the elite/top ratio is about **2.5×**—the wealthiest agents are substantially more luck-dependent than the average agent in this metric.

**Limitation.** CLC v0.1 does not perform leave-one-out re-simulation of the full event history; elite CLC may be mechanically high when many lucky doublings are required to enter the top 1%. We address this in Discussion and plan a resimulation-based CLC for robustness.

---

## 3.3 Macro state amplifies inequality and population CLC (RQ2)

### 3.3.1 Inequality (Gini)

**Macro-only ablation** (`macro_contrast_canonical.md`, same \(N=500\), \(T=60\), 30 paired seeds):

| Arm | Mean Gini | Std |
|-----|----------:|----:|
| Macro off | 0.5442 | 0.0240 |
| Macro on | 0.5810 | 0.0326 |
| **Difference** | **+0.0368** | |

In the CLC contrast pipeline (paired seeds, macro on vs baseline arm), mean Gini rises by **+0.0440** with **paired \(p<0.001\)** (`clc_contrast_canonical.md`, paired test table).

Both specifications agree on the **sign and statistical strength** of the macro effect: aggregate boom/crisis cycling increases terminal inequality.

### 3.3.2 Luck-dependence (CLC)

Paired tests (baseline vs macro-only, 30 seeds; `clc_contrast_canonical.md`):

| Outcome | Mean Δ (macro − baseline) | Paired \(p\) |
|---------|-------------------------:|-------------:|
| Gini | +0.0440 | < 0.001 |
| CLC (population) | **+0.0645** | < 0.001 |
| CLC (top 1%) | +0.0191 | 0.0007 |

**RQ2.** Macro states increase **population-mean** luck-dependence significantly. The elite mean CLC also rises (0.921 → 0.940) with paired \(p=0.0007\), but the **Top1%/Pop ratio** falls slightly (2.54 → 2.22) because macro elevates luck-dependence more broadly—not only at the top. This pattern is consistent with “green window” narratives in which opportunity shocks widen the role of luck across cohorts, not only among incumbents.

---

## 3.4 Network module (ablation, macro on)

With macro enabled, adding the preferential-attachment network and neighbor feedback (`delta_lambda=0.02`) yields a **small** further increase in mean Gini (`network_contrast_canonical.md`):

| Arm | Mean Gini | Std |
|-----|----------:|----:|
| Macro, network off | 0.5898 | 0.0287 |
| Macro, network on | 0.5947 | 0.0271 |
| **Difference** | **+0.0048** (+0.8%) | |

In the three-arm CLC table, moving from macro-only to macro+network raises mean Gini from 0.5882 to 0.6013 but leaves top-1% mean CLC essentially unchanged (0.940 → 0.939). **We do not claim strong cumulative-advantage amplification from networks in this parameterization**; the module remains available for future sensitivity analysis (homophily rewiring, crisis weak-tie breaking).

---

## 3.5 Summary of findings (linked to RQs)

| Finding | Supports | Canonical evidence |
|---------|----------|-------------------|
| Baseline reproduces high Gini + weak top talent signal | Replication | §3.1 |
| Top 1% mean CLC \(\approx 0.92\) | RQ1 | Table 1, baseline arm |
| Elite CLC \(\gg\) population CLC (ratio \(\approx 2.5\)) | RQ1 | Table 1 |
| Macro ↑ Gini (+0.037 to +0.044) | RQ2 | §3.3.1 |
| Macro ↑ population CLC (+0.065, \(p<0.001\)) | RQ2 | §3.3.2 |
| Network effect on Gini small (+0.8%) | Transparency | §3.4 |

---

## 3.6 Figures

Generated with `02_code/scripts/generate_paper_figures.py` (see `03_paper/figures/README.md`).

- **Fig 1** (`fig1_gini_histogram`): Distribution of Gini across 100 Gate 1 runs; vertical lines at 0.6, 0.85, and sample mean.  
- **Fig 2** (`fig2_clc_by_decile`): Mean CLC v0.1 by wealth decile (1–10), baseline vs macro, exemplar seed 0.  
- **Fig 3** (`fig3_macro_timeseries`): Macro state code and mean population wealth over time, macro on, seed 0.

Underlying CSVs: `03_paper/figures/data/`.

---

## 3.7 Reproducibility statement

Code, parameters (`experiment_config.py`), and locked reports are available at:

https://github.com/caroswu007-cyber/randommodeltheory-public

Commit hash should be cited at submission time. All results in this section were generated with the commands documented in `02_code/runs/README.md`.
