# W1 工程验证快照 · 2026-05-05

**用途**：固定环境版本与一次可复现的冒烟输出，供周报 / Gate 1 前对照。

## 环境与仓库

| 项 | 值 |
|---|---|
| 日期 (UTC+8) | 2026-05-05 |
| 操作系统 | Windows 10 |
| Python | 3.12.10 |
| Mesa | 3.5.1 |
| networkx | 3.6.1 |
| numpy | 2.4.4 |
| Git commit (`02_code/`) | `b03cbc6` — Pluchino baseline MVP；`d542d9a` — `runs/` 验证快照纳入仓库 |

## 命令与输出（摘录）

**单元测试**

```text
> python -m pytest tests\ -q
..                                                                       [100%]
2 passed in 2.92s
```

**Hello / 小规模模拟**（非 Gate-1 全尺寸；仅冒烟）

```text
> python -m src.hello_mesa --steps 5 --agents 200
RSM / Mesa hello - Pluchino baseline v0.1
  agents=200, steps=5, seed=42
  Gini=0.0980  mean_wealth=10.40
  mean_talent_pop=0.5970  mean_talent_top1%=0.6938
OK - Mesa Model.step() + Agent.step() pipeline runs.
(sanity) run_single(seed=43) gini=0.1303
```

**说明**：Gini 与 talent 分位数会随 seed / 步数变化；全尺寸 `1000×80` + 100 次重复的 Gate-1 报告将记入后续 `runs/` 文件。

## 相关文档

- 理论 baseline：`../01_theory/变量字典_v0.1.md`
- 环境决策：`../../00_meta/决策日志/2026-05-05_W1_Mesa环境就绪.md`
- 变量字典决策：`../../00_meta/决策日志/2026-05-05_变量字典_v0.1_baseline决策.md`
