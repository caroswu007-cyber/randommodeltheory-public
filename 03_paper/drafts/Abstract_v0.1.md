# Abstract (draft v0.1)

**Word count target**: 150–250 (JASSS)

---

We extend the talent–luck agent-based model of Pluchino et al. (2018) with a macroscopic state machine (boom/crisis cycles) and introduce **Counterfactual Luck Contribution (CLC)**, a reproducible index of how much terminal wealth is associated with recorded lucky multipliers. Using a fixed-parameter pipeline (100 runs at \(N=1000\), \(T=80\)), the Pluchino-type baseline shows high inequality (mean Gini = 0.612) and, in 60% of runs, no significant talent advantage among the wealthiest 1%. In canonical ablations (\(N=500\), \(T=60\), 30 paired seeds), the top 1% show mean CLC \(\approx 0.92\) under baseline parameters—most elite wealth is tied to the lucky path in this estimator. Activating macro states raises mean Gini by +0.037 to +0.044 and increases population mean CLC by +0.065 (paired \(p<0.001\)). A preferential-attachment network module yields only a +0.8% Gini increment with macro on. Code and reports are open at https://github.com/caroswu007-cyber/randommodeltheory-public. We discuss limitations of CLC v0.1 and paths toward empirical calibration.

**Keywords**: agent-based model; inequality; luck; talent; counterfactual; Gini; computational social science
