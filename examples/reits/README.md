# REITs Example

一个“REIT 下一季度分派率”的最小示例。

## 卡片

- `problem-001`：REIT X 下一季度分派率区间；
- `research-001`：2026Q3 出租率、租金、可供分配、市值；
- `prediction-001`：在“出租率 ≥ 90%、租金不下降”的条件下，分派率 4.5%-5.0%；
- `judgment-001`：旧判断；
- `gap-001`：缺少前五大租户集中度。

## 承接

`prediction-001` → `judgment-001`：**extend**（新预测加入条件并给出区间）。

## 运行

```bash
python3 src/validate_cards.py examples/reits/cards.json
python3 src/render_mainline.py examples/reits/cards.json examples/reits/links.json
```
