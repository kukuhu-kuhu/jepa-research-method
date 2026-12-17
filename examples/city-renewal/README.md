# City Renewal Example

一个“城市更新项目会不会进入实施阶段”的最小示例。

## 卡片

- `problem-001`：B 片区是否会在 2027 年前进入实施阶段；
- `research-001`：现状与前置条件（拆迁、资金、审批）；
- `prediction-001`：在“拆迁 80% + 资金到位”的条件下，2027 年前进入实施阶段的概率；
- `judgment-001`：旧判断；
- `gap-001`：缺少 2025 年后的资金到位数据。

## 承接

`prediction-001` → `judgment-001`：**extend**（新预测加入条件）。

## 运行

```bash
python3 src/validate_cards.py examples/city-renewal/cards.json
python3 src/render_mainline.py examples/city-renewal/cards.json examples/city-renewal/links.json
```
