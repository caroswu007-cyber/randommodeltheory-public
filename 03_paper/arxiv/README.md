# arXiv preprint package (draft)

**Working title**: How Much of Success Is Luck? A Counterfactual Decomposition in an Agent-Based Model of Talent and Macro Cycles

**Authors**: [To be filled]  
**Category suggestion**: `cs.MA` (Multiagent Systems) or `econ.GN` (General Economics)  
**Code repository**: https://github.com/caroswu007-cyber/randommodeltheory-public

---

## Abstract

See `../drafts/Abstract_v0.1.md` (paste into arXiv submission form).

---

## Files to upload

| arXiv item | Source in repo |
|------------|----------------|
| PDF manuscript | Export from `../drafts/FullManuscript_skeleton_v0.1.md` (LaTeX conversion TBD) |
| Source (optional) | `../drafts/*.md` or future `latex/` |
| Ancillary | Link to GitHub only, or zip `02_code/` without `.venv` |

---

## Data Availability (paste into manuscript)

All simulation code, parameter presets, and locked numerical reports are available at:

**https://github.com/caroswu007-cyber/randommodeltheory-public**

Reproduce canonical results:

```bash
cd 02_code
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m src.run_canonical_experiments
```

Outputs: `02_code/runs/gate1_canonical.md`, `macro_contrast_canonical.md`, `network_contrast_canonical.md`, `clc_contrast_canonical.md`.

Figures: `python scripts/generate_paper_figures.py` → `03_paper/figures/`.

Cite the git commit hash used for the preprint. Random seeds and `N`, `T` are fixed in `src/experiment_config.py`.

No third-party proprietary data were used. CLC v0.1 is defined in `src/clc.py` and `01_theory/变量字典_v0.3.md` §7.1.

---

## Code Availability

License: TBD (recommend MIT or Apache-2.0 before public release).

Minimum environment: Python 3.12+, Mesa 3.5+, NumPy, SciPy, NetworkX, Matplotlib (figures only).

Tests: `pytest tests/` from `02_code/`.

---

## Submission checklist

- [ ] Author list and affiliations finalized
- [ ] Convert markdown drafts to LaTeX (JASSS or arXiv template)
- [ ] Choose license file in repo root
- [ ] Register ORCID / arXiv endorsement if needed
- [ ] Cross-check all numbers against `runs/*_canonical.md` at commit hash
- [ ] Mention JASSS submission intent in comments (optional)

---

## Version history

| Date | Commit (fill) | Note |
|------|---------------|------|
| 2026-05-26 | TBD | First internal preprint assembly |
