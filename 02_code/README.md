# Simulator (`02_code`)

Python 3.12+, Mesa 3.5. See `requirements.txt`.

## Commands

From `02_code/`:

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

.venv\Scripts\python.exe -m src.hello_mesa
.venv\Scripts\python.exe -m src.batch_gate1
.venv\Scripts\python.exe -m src.compare_macro
.venv\Scripts\python.exe -m src.compare_network
.venv\Scripts\python.exe -m src.compare_clc
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

## Main modules

| File | Role |
|------|------|
| `src/pluchino_baseline.py` | Baseline model |
| `src/macro_state.py` | Macro state machine |
| `src/network.py` | Network module |
| `src/clc.py` | CLC computation |
| `src/experiment_config.py` | Experiment presets |
| `src/run_canonical_experiments.py` | Regenerate all canonical reports |

## Mesa 3.5

Do not increment `self.steps` inside a subclass `Model.step()`; the framework counts steps. Shuffle the agent list each step before calling `Agent.step()`.

## Tests

```powershell
.venv\Scripts\python.exe -m pytest tests/ -q
```
