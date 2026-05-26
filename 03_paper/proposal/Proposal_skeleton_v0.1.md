# Research Proposal Skeleton v0.1

**Project**: Random Society Model (RSM)  
**Date**: 2026-05-05  
**Track**: Academic (B1 + B2 merged)  
**Target Journals**: JASSS (Primary), JEBO, Nature Human Behaviour (Reach)

---

## 1. Proposed Title
**How Much of Success Is Luck? A Counterfactual Decomposition Across Historical Windows**

## 2. Research Questions (RQs)
1. **Quantification**: In a multi-mechanism Agent-Based Model (ABM), what percentage of an individual's terminal wealth can be causally attributed to luck vs. talent? 
2. **Macro-Micro Interaction**: Does this "luck contribution" systematically spike during macroscopic "Green Opportunity Windows" (e.g., technological booms, institutional shifts) compared to stable periods?
3. **Behavioral Implication**: Is there a negative correlation between the objective luck contribution and the agent's subjective self-attribution (the "I built this" illusion)?

## 3. Methodology Skeleton
- **Base Model**: Extends Pluchino et al. (2018) with heterogeneous locations, networks, and macro state machines. (Currently running: v0.1 baseline).
- **Core Metric - CLC (Counterfactual Luck Contribution)**:
  - For top 20% successful agents.
  - Leave-one-lucky-event-out simulation (Shapley value inspired).
  - $CLC_i = \frac{W_i^{obs} - E[W_i^{counter}]}{W_i^{obs}}$
- **Simulation Design**: $N=1000$, $T=80$, 100 seeds. Run under `NORMAL` vs `TECH_BOOM` macro states.
- **Empirical Calibration**: Match simulated Gini and Intergenerational Elasticity (IGE) with World Inequality Database (WID) data for 25+ countries.

## 4. Expected Findings
1. **The CLC Spike**: CLC averages >65% during Green Windows, but <45% in stable periods.
2. **The Illusion of Merit**: Agents benefiting most from the window exhibit the highest discrepancy between observed wealth and talent-predicted wealth.
3. **Policy Implication**: The moral justification for progressive redistribution is mathematically stronger for cohorts that came of age during structural Green Windows.

---
*Note: This is a v0.1 skeleton. Full proposal with literature review to be completed by W3.*