# 实验报告（runs）

文件名带 `_canonical` 的是**固定参数**跑出来的结果，写论文或对外说明数字时以这些为准。

| 文件 | 生成方式 |
|------|----------|
| `gate1_canonical.md` | `python -m src.batch_gate1` |
| `macro_contrast_canonical.md` | `python -m src.compare_macro` |
| `network_contrast_canonical.md` | `python -m src.compare_network` |
| `clc_contrast_canonical.md` | `python -m src.compare_clc` |

一次重跑全部：

```powershell
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

带日期的旧文件（如 `gate1_2026-05-05.md`）可能是别的 `--runs` / 种子，**不要和 canonical 混用**。
