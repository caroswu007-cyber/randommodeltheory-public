# 随机模型论（RSM）

在 Pluchino 等人（2018）的 talent–luck 主体模型上，加了宏观景气/危机切换，以及 **CLC**（反事实运气贡献）指标，用来衡量终态财富与「已记录的幸运加倍」之间的关联。

这里只放**能跑通模拟、能核对数字**的内容。符号和机制以 [`01_theory/变量字典_v0.3.md`](01_theory/变量字典_v0.3.md) 为准。

---

## 怎么跑

```powershell
cd 02_code
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python.exe -m pytest tests/ -q
.venv\Scripts\python.exe -m src.run_canonical_experiments
```

快速试跑（规模小一些）：

```powershell
.venv\Scripts\python.exe -m src.run_canonical_experiments --quick
```

---

## 目录

| 路径 | 说明 |
|------|------|
| `01_theory/` | 变量字典 |
| `02_code/` | Mesa 模拟器与实验脚本 |
| `03_paper/` | 论文草稿、图、LaTeX（正文为英文） |

---

## 数字在哪

固定参数下的结果写在 `02_code/runs/*_canonical.md`。引用统计量请直接打开对应报告，不要只看本页。

---

## 许可

[MIT](LICENSE)
