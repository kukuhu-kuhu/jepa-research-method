# JEPA 式研究整理 / JEPA Research Method

> 一个受 JEPA 启发的**研究整理方法包**：模板、schema、提示词和一个最小示例。
> **这不是 JEPA 实现，也不是自动研究员，也不是社会模拟器。**

> **阅读文章（中文）：** [看不完、接不上、信不过：JEPA 思维与房地产研究的自我递归](https://estate.orangewiki.cn/method/)
> **适合谁：** 研究团队、智库、分析师、AI 研究助手。

![Three loops](docs/figures/three-loops.svg)

---

## 这是什么

这是一个研究方法的“工具箱”：

- 把研究知识整理成 **AI 可读的卡片**（问题卡、研究卡、预测卡、缺口卡、判断卡）；
- 用 **三环递归**（内环操作、外环学习、元环重设目标）组织研究流程；
- 用 **四道防线**（证据、判断、过程、责任）保证准确性；
- 用 **公网内容循环** 作为示范：数据、每日资讯、研究卡、周报月报、预测复盘。

它回答三个问题：

1. **看不完**：信息太多，注意力不够 → 用目标条件化，组装“最小充分上下文”。
2. **接不上**：报告是快照，判断不可积累 → 用判断图、预测卡、自动对齐。
3. **信不过**：AI 会生成，但未必可信 → 用证据链、可证伪、可审计、人类否决。

---

## 不是什么

- **不是 JEPA 实现**：我们不训练“社会 JEPA”，不声称能媲美 JEPA。
- **不是自动研究员**：当前是人机共循环，目标是人在环上；人类保留目标批准、例外审计、最终判断。
- **不是社会模拟器**：我们预测的是“新证据如何修改旧判断”，不是“社会会怎样”。
- **不是预测机器**：社会科学的预测是条件判断、机制判断、类比判断，不是精确预报。
- **不是替代研究者**：AI 接住主线，人负责判断。

---

## 三种眼光

| 眼光 | 含义 | 研究里的用法 |
|---|---|---|
| **聚光灯** | 目标条件化 | 先有问题，再决定看什么；只取最小充分上下文 |
| **留白** | mask / 未知 | 把缺失、争议、反事实、待验证显式写出来 |
| **判断** | 预测 / 证伪 | 研究输出不是资料汇编，是“条件 + 机制 + 证据 + 到期日 + 证伪”的判断 |

---

## 三环递归

```text
内环（快，分钟–小时）：目标 → 组装上下文 → 快速调取 → 判断 → 误差 → 局部更新
外环（慢，天–周）：  输入 → 整理 → 深度研究 → 预测 → 复盘 → 更新判断图
元环（自我递归，月–季）：更新主线 → 重设目标 → 改变注意力/采集 → 新输入
```

中心：**目标 / 问题（研究主线）**。它既是内环的输入，也是元环的输出。
每一圈回到同样的阶段，但中心已经不同——**螺旋上升**。

递归的不是代码，是研究目标、表征与议程；**不是自修改代码，是自我更新**。

---

## 四层 + 四卡

| 层 | 内容 | AI 怎么用 |
|---|---|---|
| **L0 证据层** | 原始数据、文档、事件、政策、行情、公告 | 按需检索证据，不读全库 |
| **L1 研究层** | 问题卡、研究卡、机制卡、案例卡、缺口 | 组装最小充分上下文 |
| **L2 预测层** | 预测卡：条件、机制、类比、置信度、到期日、证伪 | 生成条件判断，找出反例 |
| **L3 承接层** | 判断图、主线叙事、修订记录、例外审计 | 自动对齐、更新主线、提示例外 |

四张卡：

- **问题卡**：问什么、为什么问、什么会改变答案；
- **研究卡**：情境、证据、概念、机制、类比、反例、缺口；
- **预测卡**：条件、机制、类比、竞争解释、判断、置信度、到期日、证伪；
- **缺口卡**：未知、缺失、争议、待验证。

---

## 四道防线

| 防线 | 做什么 |
|---|---|
| **证据防线** | 来源、口径、日期、证据 ID；抽完必回验；缺的显示“—”；冲突并列 |
| **判断防线** | 条件、机制、证据、置信度、到期日、证伪条件 |
| **过程防线** | 门控、自检、版本、回滚、惊讶通道、自动对齐评估 |
| **责任防线** | 人类复核、例外审计、否决权、最终解释权 |

> 准确不是 AI 的承诺，是系统的性质。

---

## 仓库里有什么

| 路径 | 内容 |
|---|---|
| `docs/method.md` | 方法说明：三种眼光、三环递归、四层四卡、四道防线 |
| `docs/figures/three-loops.svg` | 三环递归图（Anthropic 编辑风格） |
| `templates/` | 问题卡、研究卡、预测卡、缺口卡、判断卡模板 |
| `schemas/card.schema.json` | 卡片 JSON Schema |
| `prompts/` | 抽取、对齐、生成预测、例外审计的提示词 |
| `examples/city-renewal/` | 城市更新最小示例（合成数据） |
| `examples/reits/` | REITs 最小示例（合成数据） |
| `src/` | 最小校验与主线渲染脚本（纯 Python 标准库） |
| `article/` | 文章《看不完、接不上、信不过》及配图 |
| `LICENSE` / `LICENSE-DOCS` | MIT（代码）+ CC BY 4.0（文档/模板/文章） |

---

## 快速开始

```bash
# 1) 校验示例卡片
python3 src/validate_cards.py examples/city-renewal/cards.json

# 2) 渲染判断承接主线
python3 src/render_mainline.py examples/city-renewal/cards.json examples/city-renewal/links.json

# 3) 换成自己的卡片
cp templates/problem-card.md templates/research-card.md templates/prediction-card.md .
```

最小示例只依赖 Python 标准库，不需要 API key，不需要模型。

---

## 示例

- `examples/city-renewal/`：一个“城市更新项目会不会进入实施阶段”的三环递归；
- `examples/reits/`：一个“REIT 下一季度分派率”的预测卡与判断承接。

示例数据是**合成数据**，只用于演示结构，不代表任何真实项目或基金。

---

## 数据与隐私

这个仓库**不包含**：

- 我们的真实数据库、原始文档、公告全文；
- 客户数据、项目数据、个人数据；
- API key、内部地址、内部交接文档。

示例是合成的；请勿把真实敏感数据提交到公开仓库。

---

## 现状与局限

- 这是 **v0.1 方法包**，不是完整软件系统；
- 当前是 **human-in-the-loop**，目标是 **human-on-the-loop**；
- 完整的自我递归循环是设计目标，不是已完成的成果；
- 社会科学不是精确预测；评估是瓶颈；AI 会 reward hack；
- 规范性判断不能自动化；人类保留最终责任。

---

## 如何引用

见 `CITATION.cff`。如果引用文章：

> 锦鲤研究院（KOI Research Institute）.《看不完、接不上、信不过：JEPA 思维与房地产研究的自我递归》. 2026-12-17.

---

## 许可证

- **代码**（`src/`）：MIT，见 `LICENSE`。
- **文档、模板、schema、提示词、文章、图**：CC BY 4.0，见 `LICENSE-DOCS`。
- 转载/再分发请保留署名「锦鲤研究院（KOI Research Institute）」并注明本仓库地址。

---

## English summary

**JEPA Research Method** is a method kit — templates, schemas, prompts, and a minimal example — for organizing research as a self-correcting loop. It is inspired by JEPA's core ideas (target-conditioned prediction, masking, representation learning), but it is **not** a JEPA implementation, an autonomous researcher, or a social simulator.

The kit proposes three lenses (spotlight, blank, judgment), three loops (operation, learning, agenda), four layers (evidence, research, prediction, continuity), and four defenses (evidence, judgment, process, responsibility). The current version is human-in-the-loop; the goal is human-on-the-loop.

License: MIT for code, CC BY 4.0 for docs/templates/article.

---

**如果这套方法对你有用：** 给仓库一个 star，开一个 issue，或者告诉我们缺什么。
