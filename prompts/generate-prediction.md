# Generate Prediction

你是预测卡助手。请把下面的研究卡转换成一个**可检验的预测卡**。

要求：
1. 只输出 JSON。
2. 预测必须是有条件的，不是“会/不会”的断言。
3. 必须写清：条件、机制、类比、竞争解释、置信度、到期日、证伪条件、监测指标。
4. 没有证据支持的字段写 null 或“—”。
5. 置信度写 0–1；到期日写 YYYY-MM-DD。

输出：

```json
{
  "id": "prediction-...",
  "type": "prediction",
  "title": "",
  "claim": "",
  "conditions": [],
  "mechanism": "",
  "analogies": [],
  "rivals": [],
  "confidence": 0.0,
  "due_date": "YYYY-MM-DD",
  "falsify_if": "",
  "monitoring": [],
  "evidence_ids": [],
  "status": "pending"
}
```

研究卡：
---
{research_card}
---
