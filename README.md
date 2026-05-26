# Random Society Model (RSM)

Extension of Pluchino et al. (2018) with macro boom/crisis cycles and a **Counterfactual Luck Contribution (CLC)** index. This repository holds the simulator, fixed-parameter experiment reports, and paper drafts.

Symbols and mechanism defaults: [`01_theory/variable_dictionary_v0.3.md`](01_theory/variable_dictionary_v0.3.md).

---

## Run the model

```powershell
cd 02_code
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest tests/ -q
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

Faster check: `python -m src.run_canonical_experiments --quick`

---

## Layout

| Path | Contents |
|------|----------|
| `01_theory/` | Variable dictionary |
| `02_code/` | Mesa implementation |
| `03_paper/` | Draft text, figures, LaTeX |

---

## Numbers

Use `02_code/runs/*_canonical.md` for cited statistics. Results are from a stylized ABM, not an empirical fit to any country.

---

## License

[MIT](LICENSE)
