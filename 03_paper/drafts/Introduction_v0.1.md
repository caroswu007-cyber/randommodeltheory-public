# Introduction (draft v0.1)

**Working title**: How Much of Success Is Luck? A Counterfactual Decomposition in an Agent-Based Model of Talent and Macro Cycles

**Target journal**: JASSS  
**All empirical claims in Results must match**: `02_code/runs/*_canonical.md` (2026-05-26)

---

## 1. Opening

Societies routinely reward a small elite with disproportionate wealth. A dominant cultural narrative attributes this outcome primarily to talent, effort, and merit. An alternative tradition—from classical luck ethics to modern inequality economics—emphasizes random events, timing, and structural position. Pluchino et al. (2018) showed in a minimalist agent-based model (ABM) that **the most successful individuals are not the most talented**: stochastic lucky and unlucky events, filtered by talent, can generate heavy-tailed wealth distributions and decouple terminal success from ability.

That result establishes *that* luck matters, but not *how much* of terminal success can be attributed to luck in a counterfactual sense, nor how macroscopic regimes (booms, crises, institutional shifts) reshape the luck channel. This paper extends the Pluchino framework with (i) an explicit **macro state machine** and (ii) a measurable **Counterfactual Luck Contribution (CLC)** index, and reports reproducible simulation evidence on when inequality and luck-dependence intensify.

---

## 2. Related work

### 2.1 Talent, luck, and meritocracy narratives

Economists and philosophers have long questioned pure meritocracy. Frank (2016) argues that random advantage compounds through tournament structures and social feedback, while popular accounts (Watts, 2011) stress hindsight bias in explaining success. These perspectives motivate **quantitative** rather than purely rhetorical treatments.

Pluchino et al. (2018) provide the closest ABM precedent: agents with heterogeneous talent experience lucky/unlucky events that multiply wealth; talent gates lucky payoffs. Their model generates high inequality and shows that the most successful agents are typically **not** the most talented. We replicate and extend this framework under documented parameters (Gate 1, Section 3.1) and treat it as the empirical anchor for all extensions.

### 2.2 Inequality, cumulative advantage, and networks

Merton (1968) coined the Matthew effect: early advantage begets reputation and resources. Barabási and Albert (1999) show how preferential attachment yields heavy-tailed degree distributions—a metaphor for rich-get-richer dynamics. Granovetter (1973) and Burt (1992) emphasize weak ties and structural holes as channels for **non-redundant** information and opportunity.

We implement a minimal network layer (preferential-attachment backbone plus lucky-neighbor feedback on event rates) to test whether cumulative advantage through contacts amplifies inequality beyond macro shocks. Canonical results show only a **+0.8%** mean Gini increment with macro already on (Section 3.4), a finding we report without embellishment.

### 2.3 Macro volatility, crises, and “green windows”

Macroeconomics and finance document state-dependent volatility: crises destroy wealth broadly but also redistribute opportunity (Taleb, 2012). Piketty (2014) places inequality in long-run institutional context; our module is far more stylized—a four-state semi-Markov machine (normal, tech boom, systemic crisis, recovery) scaling event intensity and lucky odds.

The design serves a specific theoretical purpose: to ask whether **aggregate regime shifts** alter not only inequality (Gini) but also the **counterfactual share of luck** in terminal wealth (CLC). Results support amplification of both (Section 3.3).

### 2.4 Agent-based methodology and reproducibility

JASSS and related venues increasingly expect ODD-compliant documentation (Grimm et al., 2010) and reproducible code. Railsback and Grimm (2019) and surveys of JASSS practice (e.g., Diener et al., 2020) inform our reporting standards. We use Mesa 3.x for the reference implementation and publish locked `*_canonical.md` reports plus one-command regeneration.

### 2.5 Counterfactual and attribution methods

Shapley (1953) values and modern causal inference (Imbens and Rubin, 2015) inspire our CLC agenda: decompose an outcome into contributions of stochastic components. Full Shapley-over-events resimulation is computationally heavy at scale; **CLC v0.1** uses multiplicative removal of recorded lucky wealth boosts as a transparent first estimator, with leave-one-out resimulation planned as robustness (Discussion §4.5).

### 2.6 Gap statement

Prior ABM work establishes that luck can dominate labels of success (Pluchino et al., 2018) but rarely reports a **per-agent counterfactual luck share** or its response to **macro regimes**. This paper fills that gap with CLC v0.1, macro ablations, and an open replication package—while deferring belief modules, empirical calibration, and strong network effects to future work.

---

## 3. Research questions

**RQ1 (Quantification).** In an ABM extending Pluchino (2018), what share of terminal wealth among highly successful agents is attributable to recorded lucky multipliers under a counterfactual definition (CLC)?

**RQ2 (Macro–micro).** Does activating macro states that combine technological booms and systemic crises **increase** (a) terminal inequality (Gini) and (b) population- and elite-level CLC relative to a stationary baseline?

**RQ3 (Behavior — future work).** Do agents with high CLC exhibit lower alignment between objective luck and subjective self-attribution? *Not tested in the present draft; requires an explicit belief module (OQ-8 in the project dictionary).*

---

## 4. Contributions (this draft)

1. **Replication package** for Pluchino-style dynamics at \(N=1000\), \(T=80\), with pre-registered Gate 1 criteria (Gini band + top-1% talent test).

2. **CLC v0.1**, a reproducible counterfactual luck metric implemented in open code, with canonical ablation reports.

3. **Evidence that macro cycles amplify both inequality and luck-dependence** in the population mean CLC (paired across 30 seeds, \(p<0.001\)).

4. **Honest reporting of weak network effects** under the current preferential-attachment + feedback parameterization (+0.8% mean Gini with macro on).

5. **Public repository** with experiment presets, canonical reports, and Cursor/agent governance for continued replication (see `AGENTS.md`).

---

## 5. Paper roadmap

Section 2 (Methods) describes the model, macro module, CLC estimator, and experimental design. Section 3 (Results) presents only numbers from canonical runs. Section 4 (Discussion) interprets findings, states limitations of CLC v0.1, and outlines calibration to empirical inequality data as future work. Section 5 concludes.

---

## 6. Note on scope

This draft **does not** claim cross-country calibration (WID/IGE) or full leave-one-out CLC resimulation. Those are scheduled extensions once Gate 2 peer pre-review is complete. Numbers in the Results section must not be updated without re-running `python -m src.run_canonical_experiments` and editing `runs/*_canonical.md`.
