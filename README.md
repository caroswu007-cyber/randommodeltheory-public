# Random Society Model (RSM)

Agent-based extension of Pluchino et al. (2018) with macro boom/crisis cycles and **Counterfactual Luck Contribution (CLC)**. This repository contains only materials needed to **reproduce simulations and read the paper draft** (MIT license).

**Full project workspace** (books, cases, internal gates) is private.

---

## Quick start

```powershell
cd 02_code
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest tests/ -q
.venv\Scripts\python.exe -m src.run_canonical_experiments --quick
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

Canonical numbers: `02_code/runs/*_canonical.md`.

---

## Repository layout

| Path | Content |
|------|---------|
| [`01_theory/变量字典_v0.3.md`](01_theory/变量字典_v0.3.md) | Symbols and mechanisms (SSOT) |
| [`02_code/`](02_code/) | Mesa simulator |
| [`03_paper/`](03_paper/) | Drafts, figures, LaTeX, arXiv pack |

---

## Headline results (stylized ABM, not country claims)

- Baseline mean Gini ≈ **0.612** (N=1000, T=80, 100 runs)
- Top 1% mean CLC (v0.1) ≈ **0.92** (N=500, T=60, 30 paired seeds)
- Macro ON: ΔGini **+0.037–0.044**, ΔCLC(pop) **+0.065** (paired p<0.001)
- Network ON (macro on): ΔGini **+0.8%** (weak)

CLC v0.1 is a multiplicative counterfactual estimator, not full path resimulation.

---

## Citation

TBD after publication. Preprint planned (arXiv).

---

## License

MIT — see [LICENSE](LICENSE).
