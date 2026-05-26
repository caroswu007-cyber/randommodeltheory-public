# 02_code · 模拟器代码

随机社会模型的可运行实现，是学术轨与科普轨的共享内核。

## 技术栈
- **主框架**：Python + Mesa（Agent-Based Modeling）
- **数据分析**：Pandas / NumPy / SciPy
- **可视化**：Matplotlib / Plotly / D3.js（前端 demo）
- **测试**：pytest
- **环境管理**：venv 或 conda

## 子目录
- `src/` —— 主源码模块
  - `agents.py` —— Agent 定义（属性、行为）
  - `model.py` —— Mesa Model 主类
  - `events.py` —— 事件生成器
  - `network.py` —— 网络反馈机制
  - `macro_state.py` —— 宏观状态机
  - `metrics.py` —— Gini / Pareto α / IGE / CLC 等指标
- `tests/` —— 单元测试
- `notebooks/` —— 探索性 Jupyter notebooks
- `requirements.txt` —— 依赖列表

## W1 快速上手（Windows）

前置：**Python 3.12+**（本项目通过 `winget install Python.Python.3.12` 安装）。

在 `02_code/` 目录下：

```powershell
# 创建虚拟环境并安装依赖
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" -m venv .venv       # 路径按本机安装为准
.\.venv\Scripts\pip.exe install -r requirements.txt

# Hello / Pluchino baseline 冒烟运行（默认 200 个 agent、5 步）
.\.venv\Scripts\python.exe -m src.hello_mesa

# 全参数 Gate-1 尺寸（1000 agent × 80 步，较慢）
.\.venv\Scripts\python.exe -m src.hello_mesa --agents 1000 --steps 80 --seed 42
```

当前已实现模块（v0.1）：

| 文件 | 说明 |
|---|---|
| `src/metrics.py` | Gini、截断正态 talent 抽样 |
| `src/pluchino_baseline.py` | **Pluchino 2018 最小对齐**：事件率 λ、 lucky / unlucky、talent 过滤翻倍/腰斩 |
| `src/hello_mesa.py` | CLI 入口 |

**Mesa 3.5 说明**：已无 `RandomActivation`。框架把你在子类里写的 `step()` 存为 `_user_step`，由内部 `_do_step` 调用；**不要**在 `step()` 里再 `self.steps += 1`（会重复计数）。每步在 `step()` 内对 agent 列表 `shuffle` 后依次调用 `Agent.step()` 即可。

**依赖注意**：`mesa` 会拉取 `pandas` / `scipy`；另外需显式安装 `networkx`（已写入 `requirements.txt`），否则 `import mesa` 会失败。

### Gate 1 批量（Pluchino 对齐）

```powershell
.\.venv\Scripts\python.exe -m src.batch_gate1 --runs 100 --start-seed 0
```

报告写入 `runs/gate1_YYYY-MM-DD.md`。详见最近一次 [`runs/gate1_2026-05-05.md`](runs/gate1_2026-05-05.md)。

### 单元测试（可选）

```powershell
.\.venv\Scripts\pip.exe install pytest
.\.venv\Scripts\python.exe -m pytest tests\ -q
```

## 里程碑
- M3：MVP baseline 跑通 + 复现 Pluchino 2018
- M6：v0.5 公开测试版 + CLC 算法
- M9：v1.0 GitHub 公开
- M12：v1.1 + 教学包

## 开发原则
- 所有发表与传播的断言必须在此处可复现
- 关键 commit 打 tag（如 `v0.5-beta`、`v1.0-release`）
- 有 PR 模板与 issue 模板（待 W2 添加）
