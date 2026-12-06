# 矿井通风摩擦阻力计算器 / Mine Ventilation Friction Calculator

一个很小的 Python 工具：算巷道的摩擦风阻和风压损失。写给采矿工程课程作业和日常速算用的，零依赖，只用标准库。

A tiny zero-dependency Python tool for mine ventilation friction-resistance calculation, written for mining-engineering coursework and quick hand checks.

## 公式 / Formula

巷道摩擦风阻（单位：N·s²/m⁸）：

```
R = α · L · U / S³
```

摩擦风压损失（单位：Pa）：

```
h = R · Q²
```

- `α` — 摩擦阻力系数 / friction coefficient (N·s²/m⁴)
- `L` — 巷道长度 / roadway length (m)
- `U` — 巷道净周长 / roadway perimeter (m)
- `S` — 巷道净断面积 / cross-section area (m²)
- `Q` — 风量 / airflow (m³/s)

## 用法 / Usage

```bash
# 算一条主进风巷：α=0.0035，L=500 m，U=14.5 m，S=12 m²，Q=30 m³/s
python -m mine_vent.friction --alpha 0.0035 --length 500 --perimeter 14.5 --area 12 --airflow 30
```

输出示例：

```
R = 0.014685 N·s²/m⁸
h = 13.22 Pa
```

也可以当库用：

```python
from mine_vent.friction import friction_resistance, pressure_drop

R = friction_resistance(alpha=0.004, length=100, perimeter=12, area=10)
h = pressure_drop(R, airflow=10)
```

## 测试 / Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT
