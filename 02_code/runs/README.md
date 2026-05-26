# Experiment reports

Files named `*_canonical.md` use fixed presets from `experiment_config.py`. Cite these when reporting model statistics.

| Report | Command |
|--------|---------|
| `gate1_canonical.md` | `python -m src.batch_gate1` |
| `macro_contrast_canonical.md` | `python -m src.compare_macro` |
| `network_contrast_canonical.md` | `python -m src.compare_network` |
| `clc_contrast_canonical.md` | `python -m src.compare_clc` |

Regenerate all:

```powershell
.venv\Scripts\python.exe -m src.run_canonical_experiments
```
