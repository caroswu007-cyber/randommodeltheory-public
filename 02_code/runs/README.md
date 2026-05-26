# `runs/` — 可复现实验报告

## 权威报告（canonical）

由 `experiment_config.py` 固定参数生成，**以此为准**写决策日志与论文/科普引用：

| 文件 | 命令 |
|------|------|
| `gate1_canonical.md` | `python -m src.batch_gate1` |
| `macro_contrast_canonical.md` | `python -m src.compare_macro` |
| `network_contrast_canonical.md` | `python -m src.compare_network` |
| `clc_contrast_canonical.md` | `python -m src.compare_clc` |

一键重跑全部：

```powershell
cd 02_code
.venv\Scripts\python.exe -m src.run_canonical_experiments
# 快速 smoke（Gate1 仅 20 runs）：
.venv\Scripts\python.exe -m src.run_canonical_experiments --quick
```

## 归档

带日期的旧报告（如 `gate1_2026-05-05.md`）可能使用不同 `--runs` / `--start-seed`，**勿与 canonical 混用**。
