# CLC Contrast Report (v0.1 multiplicative estimator)

**Generated**: 2026-05-26 09:05 中国标准时间
**Preset**: N=500, T=60, seeds `0..29` (paired across arms)
**Estimator**: `CLC_i = (W_obs - W_obs/luck_mult_product) / W_obs` — see `src/clc.py`

| Arm | Mean Gini | Mean CLC (pop) | Mean CLC (top 1%) | Top1%/Pop |
|---|---:|---:|---:|---:|
| baseline_v01 | 0.5442 (std=0.0240) | 0.3632 | 0.9209 | 2.542 |
| macro_only | 0.5882 (std=0.0289) | 0.4277 | 0.9401 | 2.218 |
| macro_network | 0.6013 (std=0.0400) | 0.4341 | 0.9393 | 2.179 |

## Paired tests (baseline vs macro_only, per seed)

| Metric | Mean Δ (macro − baseline) | p-value (paired t) |
|---|---:|---:|
| Gini | +0.0440 | 0.0000 |
| CLC (pop) | +0.0645 | 0.0000 |
| CLC (top 1%) | +0.0191 | 0.0007 |

## Interpretation

- **Top1%/Pop > 1** means wealthiest 1% rely more on recorded lucky multipliers than the average agent.
- Compare arms: macro raises mean population CLC and Gini in this preset.
- This is **v0.1 CLC**, not full leave-one-out resimulation (planned M5–M6).
