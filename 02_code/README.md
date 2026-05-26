# 模拟器（02_code）

Python 3.12+，Mesa 3.5。依赖见 `requirements.txt`。

## 常用命令

在 `02_code/` 下：

```powershell
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt

# 冒烟
.venv\Scripts\python.exe -m src.hello_mesa

# 复现 Pluchino 基线（100 次，较慢）
.venv\Scripts\python.exe -m src.batch_gate1

# 宏观 / 网络 / CLC 对比实验
.venv\Scripts\python.exe -m src.compare_macro
.venv\Scripts\python.exe -m src.compare_network
.venv\Scripts\python.exe -m src.compare_clc

# 一次跑齐 canonical 报告
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

## 主要源码

| 文件 | 作用 |
|------|------|
| `src/pluchino_baseline.py` | 基线模型 |
| `src/macro_state.py` | 宏观状态机 |
| `src/network.py` | 网络模块 |
| `src/clc.py` | CLC 计算 |
| `src/experiment_config.py` | 实验参数预设 |
| `src/run_canonical_experiments.py` | 批量生成报告 |

## Mesa 3.5

子类 `Model.step()` 里**不要**再写 `self.steps += 1`（框架会记步数）。每步对 agent 列表 shuffle 后依次调用 `Agent.step()` 即可。

## 测试

```powershell
.venv\Scripts\python.exe -m pytest tests/ -q
```
