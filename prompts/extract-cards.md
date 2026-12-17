# Extract Cards

你是研究整理助手。请从下面的材料中抽取**问题卡、研究卡、缺口卡**。

要求：
1. 只输出 JSON，不要解释。
2. 每条事实必须能在原文找到；找不到的写 null。
3. 不要补数据、不要跨来源借数。
4. 保留来源、日期、口径。

输出结构：

```json
{
  "problem_cards": [{"id": "problem-...", "type": "problem", "title": "", "question": "", "why_now": "", "scope": "", "what_would_change_the_answer": [], "gaps": []}],
  "research_cards": [{"id": "research-...", "type": "research", "title": "", "question": "", "context": "", "evidence": [], "concepts": [], "mechanism": "", "analogies": [], "rival_explanations": [], "gaps": [], "sources": []}],
  "gap_cards": [{"id": "gap-...", "type": "gap", "title": "", "gap": "", "why_it_matters": "", "what_would_fill_it": ""}]
}
```

材料：
---
{text}
---
