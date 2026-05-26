# Discussion (draft v0.1)

**Locks to**: `Results_v0.1.md` and `02_code/runs/*_canonical.md` (2026-05-26)

---

## 4.1 Summary

We extended a widely cited talent–luck ABM (Pluchino et al., 2018) with macro regime switching and a counterfactual luck metric (CLC). Three stylized facts emerge from locked simulations.

First, the baseline replicates high terminal inequality (mean Gini \(\approx 0.61\) over 100 runs) and, in most runs, no statistically detectable talent advantage among the wealthiest 1%. This supports using the model as a transparent sandbox for luck-dominated success.

Second, CLC v0.1 shows that **elite terminal wealth is overwhelmingly associated with recorded lucky multipliers** in this environment: mean CLC among the top 1% is about **0.92** under baseline parameters, compared with **0.36** for the full population—a ratio near **2.5**. The metric is deliberately simple; still, it makes “how much luck” a discussable quantity rather than a metaphor.

Third, **macro states that alternate booms and crises raise both inequality and population-level luck-dependence** (paired \(\Delta\)Gini \(\approx +0.04\), \(\Delta\)CLC(pop) \(\approx +0.065\), both \(p<0.001\)). This is our main novel comparative static for RQ2: aggregate timing shifts the luck channel, not only individual talent draws.

Network feedback with preferential attachment, as parameterized, adds only about **+0.8%** to mean Gini when macro is on. We treat this as an honest negative result: cumulative advantage is not automatically large; topology and feedback strength matter.

---

## 4.2 Relation to Pluchino (2018) and the meritocracy debate

Pluchino et al. established that microscopic luck events, combined with multiplicative updates filtered by talent, generate macroscopic “unmerited” success. Our Gate 1 batch tightens that claim under documented parameters and pre-registered checks.

CLC pushes one step further by attaching a **scalar counterfactual** to each trajectory. Critics may argue that multiplicative removal of lucky boosts is not a full causal counterfactual; we agree. Even so, the gap between population and elite CLC is large enough to motivate richer estimators (leave-one-out resimulation, Shapley over events) without abandoning the qualitative point: **in this class of models, being at the top correlates with having accumulated more lucky multipliers along the path**.

The weak talent signal at the top and high elite CLC are mutually reinforcing narratives. Empirical societies are more complex—talent is multidimensional, institutions matter—but the ABM clarifies a mechanism that meritocratic rhetoric often underweights.

---

## 4.3 Macro cycles as “luck amplifiers”

The macro module is a stylized stand-in for technological booms, financial crises, and recoveries. It scales event arrival rates and tilts lucky versus unlucky odds. When activated, it increases Gini and raises mean CLC in the population.

An intriguing detail is that the **Top1%/Pop CLC ratio declines slightly** when macro is on (from about 2.54 to 2.22). Macro lifts luck-dependence more broadly, partially closing the gap between elites and the average agent. Interpretationally, this may resemble periods when aggregate turbulence makes “being in the right place at the right time” more common across the distribution, not only for incumbents. We do not over-interpret this without state-resolved CLC time series; it is a hypothesis for the next analysis pass.

For policy discourse, we remain cautious: the model is not calibrated to a country-year panel. Still, the result motivates **time-contingent** views of redistribution and insurance—cohorts entering during volatile macro regimes may face structurally different luck exposure, echoing “green window” narratives in the project’s B1 angle.

---

## 4.4 Networks and cumulative advantage

Social networks enter ABM accounts of inequality through preferential attachment, homophily, and peer influence on opportunities. Our implementation feeds lucky neighbors’ successes into higher event rates for contacts. Under `delta_lambda = 0.02` and a Barabási–Albert backbone, the incremental effect on Gini is small once macro is active.

Possible explanations include: (i) macro shocks already dominate variance; (ii) lucky detection and feedback are too noisy at \(N=500\); (iii) parameters need calibration to empirical degree distributions. Future work should test rewiring under crisis, strong/weak tie asymmetry (Granovetter), and wealth-homophily maintenance—mechanisms already sketched in the variable dictionary but not fully exercised here.

Reporting a **null or weak network result** is scientifically valuable for JASSS readers who might otherwise assume networks must amplify inequality in every ABM extension.

---

## 4.5 CLC v0.1: limitations and upgrade path

**Limitation 1 — Multiplicative counterfactual.** Removing recorded lucky products does not re-draw counterfactual event sequences; unlucky shocks and talent filtering remain entangled.

**Limitation 2 — Mechanical elite CLC.** Agents need several lucky doublings to reach the top 1%; CLC may partly reflect definitional coupling between “many lucky hits” and “high wealth.”

**Limitation 3 — No belief module.** RQ3 on subjective self-attribution is not tested.

**Upgrade path.** Implement leave-one-out lucky-event resimulation (or Shapley values over a sampled event subset) and compare rankings with CLC v0.1. If rankings are stable, v0.1 suffices for communication; if not, report v2 as primary.

---

## 4.6 Empirical calibration and external validity

This draft deliberately stops before matching World Inequality Database moments or intergenerational elasticity. Calibration is scheduled as a separate milestone to avoid overfitting a storytelling model.

When calibration arrives, we expect to tune \(\lambda_0\), macro transition rates, and possibly network parameters—not to erase the role of luck, but to place magnitudes on real-world scales. Until then, all quantitative claims are **in-model** claims.

---

## 4.7 Reproducibility and open science

Agent-based papers face replication friction. We mitigate this by:

- A public monorepo with `experiment_config.py` and `*_canonical.md` reports;
- One-command regeneration (`run_canonical_experiments`);
- Documented agent rules (`AGENTS.md`) for continued development.

We encourage reviewers to re-run the canonical pipeline and, if desired, a `--quick` smoke subset before accepting numerical tables.

---

## 4.8 Conclusion (section preview)

The model suggests that **luck’s share of terminal success is large at the top, and macro volatility can widen luck’s role in the population**. Networks, as currently parameterized, are secondary. The next phase is methodological refinement of CLC, selective empirical calibration, and—separately—translation for public communication under the project’s dual-track mandate, without conflating stylized ABM results with normative certainty.
