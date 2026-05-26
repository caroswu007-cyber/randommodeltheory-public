# Network contrast (canonical)

**Generated**: 2026-05-26 09:04 中国标准时间
**Preset**: N=500, T=60, macro=ON, seeds `0..29` (**paired**)
**Reproduce**: `python -m src.compare_network`
**Network params**: `delta_lambda=0.02` (see `src/network.py`)

## Results
| Arm | Mean Gini | Std |
|---|---:|---:|
| No Network | 0.5898 | 0.0287 |
| With Network | 0.5947 | 0.0271 |

**Delta**: +0.0048 (+0.8%)

**Conclusion**: Network module **modestly increases inequality**. Feedback: `RSNetwork.step` → `network_boost` → `effective_lambda`.
