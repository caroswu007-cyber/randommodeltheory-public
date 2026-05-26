# Macro State contrast (canonical)

**Generated**: 2026-05-26 09:03 中国标准时间
**Preset**: N=500, T=60, seeds `0..29` (**paired**, same seed both arms)
**Reproduce**: `python -m src.compare_macro`

## Results
| Arm | Mean Gini | Std |
|---|---:|---:|
| No Macro | 0.5442 | 0.0240 |
| With Macro | 0.5810 | 0.0326 |

**Delta**: +0.0368

MacroState (TECH_BOOM + SYSTEMIC_CRISIS) increases inequality when delta > 0 (expected).
