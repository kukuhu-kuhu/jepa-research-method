# Examples

两个最小示例：

- `city-renewal/`：城市更新项目的“2027 年前是否进入实施阶段”；
- `reits/`：REIT 下一季度分派率区间预测。

两个例子都使用**合成数据**，只用于演示卡片结构、判断承接和最小脚本。请勿把它们当作真实项目或基金的数据。

运行：

```bash
python3 src/validate_cards.py examples/city-renewal/cards.json
python3 src/render_mainline.py examples/city-renewal/cards.json examples/city-renewal/links.json
```
