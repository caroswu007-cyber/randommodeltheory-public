# Baseline replication (canonical batch)

- **Generated**: 2026-05-26 09:03 中国标准时间
- **Preset**: N=1000, T=80, λ=0.05, seeds `0` … `99` (100 runs)
- **Code**: `src/pluchino_baseline.py` (macro=OFF, network=OFF)
- **Reproduce**: `python -m src.batch_gate1` from `02_code/`

## Criteria

1. Gini ∈ [0.6, 0.85]
2. Top 1% wealth vs rest talent: Welch t-test **p > 0.05**

## Aggregate

| Metric | Value |
|---|---|
| Mean Gini | 0.6118 |
| Std Gini | 0.0246 |
| Min / Max Gini | 0.5616 / 0.6837 |
| Fraction Gini in band | 66.00% |
| Fraction talent p > 0.05 | 60.00% |
| Fraction **both** | 41.00% |
| Mean p-value | 0.1812 |

## Note

This file is the reference report for the baseline preset. Older runs with different `--runs` or `--start-seed` are archival only.
