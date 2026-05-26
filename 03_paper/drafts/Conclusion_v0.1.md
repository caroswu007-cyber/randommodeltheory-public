# Conclusion (draft v0.1)

---

## 5. Conclusion

We asked how much of simulated success is luck, and whether aggregate macro regimes change that answer. Using a reproducible extension of Pluchino et al. (2018) with semi-Markov macro states and Counterfactual Luck Contribution (CLC) v0.1, three conclusions follow from the fixed-parameter experiments reported above.

**First**, microscopic luck events filtered by fixed talent generate high terminal inequality (mean Gini \(\approx 0.612\) over 100 baseline runs) and, in 60% of runs, no detectable talent advantage among the wealthiest 1%. The baseline remains a credible sandbox for meritocracy critiques.

**Second**, elite wealth is overwhelmingly associated with recorded lucky multipliers in CLC v0.1: mean CLC \(\approx 0.92\) for the top 1% versus \(\approx 0.36\) for the population (ratio \(\approx 2.5\)). The metric is deliberately simple and not a full causal counterfactual; even so, it quantifies a mechanism that narrative accounts often leave implicit.

**Third**, alternating booms and crises (macro module on) raise inequality and population-level luck-dependence (paired \(\Delta\)Gini \(\approx +0.04\), \(\Delta\)CLC(pop) \(\approx +0.065\), both \(p<0.001\)). Preferential-attachment network feedback, as parameterized, adds only about +0.8% to mean Gini when macro is active—an honest null that future work should revisit with crisis rewiring and calibrated topology.

**Implications.** For computational social science, RSM shows that “how much luck” can be reported as a distributional statistic, not only as rhetoric. For policy discourse we remain cautious: the model is not calibrated to country panels. Still, cohorts entering volatile macro regimes may face structurally different luck exposure when macro states raise population-level CLC.

**Next steps.** (i) CLC v2 via leave-one-out lucky-event resimulation; (ii) macro-dependent inheritance for institutional transition scenarios; (iii) a position or belief module and empirical calibration.

Code, canonical reports, and figures: https://github.com/caroswu007-cyber/randommodeltheory-public (MIT).
