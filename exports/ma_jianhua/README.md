# 马建华 · 批判样本

- 单位：南京医科大学附属南京医院（南京市第一医院）
- 科室：内分泌代谢科
- 样本口径：该教师在 `metadata/papers.jsonl` 中 high/medium 匹配、且已完成批判的论文，共 **7** 篇（全部有 OA 全文）

## 论文清单

| # | 年份 | 期刊 | 题名 | DOI | 证据基础 | 评级 | 结论 |
|---|---:|---|---|---|---|---|---|
| 1 | 2026 | Diabetes, metabolic syndrome and obesity : targets and therapy | Polyethylene Glycol Loxenatide Selectively Reduces Adiposity While Pre | `10.2147/dmso.s592044` | 全文 | 中 | 需修正后引用 |
| 2 | 2026 | Frontiers in endocrinology | Dapagliflozin associates with heart rate variability decline in T2DM p | `10.3389/fendo.2026.1809146` | 全文 | 高 | — |
| 3 | 2026 | Scientific reports | Effects of mulberry twig alkaloids and canagliflozin in inadequately c | `10.1038/s41598-026-48843-2` | 全文 | 中 | 需修正后引用 |
| 4 | 2026 | Frontiers in endocrinology | Efficacy of 12-week treatment with polyethylene glycol loxenatide in o | `10.3389/fendo.2026.1810786` | 全文 | 中 | 不建议引用 |
| 5 | 2026 | Nutrition & diabetes | Heterogeneous effect of saxagliptin on glucose fluctuation and β-cell  | `10.1038/s41387-026-00411-3` | 全文 | 中 | 需修正后引用 |
| 6 | 2026 | Endocrinology and metabolism (Seoul, Korea) | Distinct Pituitary-Adrenal Responses to Hypoglycemia in Type 1 and Typ | `10.3803/enm.2025.2479` | 全文 | 低 | — |
| 7 | 2026 | International journal of molecular medicine | Role and mechanisms of ferroptosis in cognitive impairment: From molec | `10.3892/ijmm.2025.5725` | 全文 | 中 | 可引用 |

## 目录结构

```
papers/<paper_id>/
  paper.pdf     开放获取全文（若该篇有 OA）
  pass1.md      方法与统计
  pass2.md      证据强度与结论边界
  pass3.md      写作、报告规范与可复现性
  verdict.md    三条核心问题 + 评级 + 引用建议 + 无法核实清单
```

## 阅读须知

- 评级针对**单篇论文**的证据强度与可引用性，不构成对该教师学术水平的评价。
- 仅摘要批判的篇目在 pass1–3 与 verdict 首行均标注“非全文批判（仅摘要+元数据）”，其方法与统计细节一律标为“无法核实（需全文）”。
- 作者匹配为“单位反查 + 姓名求交”的启发式结果，存在同名误配可能；本样本已优先选取同科室、单位串一致的篇目，但不等同于作者身份确证。
- 每份批判文件末行标注 `DeepSeek`。

## 逐篇要点

1. **Polyethylene Glycol Loxenatide Selectively Reduces Adiposity**（Diabetes, metabolic syndrome and obesity : targets and therapy，2026）— 全文批判，评级 中，需修正后引用。
   核心问题：**问题 1（第一遍，重要）：统计方法与摘要不一致，22 项检验零校正。** 方法写"Student's t 检验与 Mann–Whitney U 检验"（第 226–230 行），摘要写配对 t／Wilcoxon 符号秩；配对设计用独立样本检验是错误。表 2–3、5–6 共 22 项配对比较全部按 P<0.05 判读、无校正，而体重、BMI、FMI、腰臀比

2. **Dapagliflozin associates with heart rate variability decline**（Frontiers in endocrinology，2026）— 全文批判，评级 高，结论未明示。
   核心问题：**问题 1（第二遍，致命）：题名与摘要结论把效应方向说反了。** 摘要 Conclusion 为"dapagliflozin use was associated with a decline in HRV"，题名亦为"Dapagliflozin associates with heart rate variability decline"；而结果是达格列

3. **Effects of mulberry twig alkaloids and canagliflozin in inad**（Scientific reports，2026）— 全文批判，评级 中，需修正后引用。
   核心问题：**问题 1（第一遍，最要害）：结论的"等效"没有任何统计基础，且同一指标在三处归属矛盾。** 样本量按"均数差 0%、SD 1.0%"计算，隐含非劣界值约 0.76 个百分点却从未定义；结论仅凭组间 P=0.582 与 P>0.05 推出 "comparable"。更严重的是 TIR：摘要（SZ-A 72.08% / 卡格列净 73.85%）、结果节图 2

4. **Efficacy of 12-week treatment with polyethylene glycol loxen**（Frontiers in endocrinology，2026）— 全文批判，评级 中，不建议引用。
   核心问题：1. **单臂前后对照无法归因（第一遍）**：无对照、无盲法，全部受试者同时接受标准化饮食、限制运动与 4 周随访，入组门槛又要求 HbA1c≥7.5% 且方案稳定 2 个月以上；ΔHbA1c −1.88%、ΔTIR +27.4 个百分点在药物、共同干预与向均值回归之间不可拆分。

5. **Heterogeneous effect of saxagliptin on glucose fluctuation a**（Nutrition & diabetes，2026）— 全文批判，评级 中，需修正后引用。
   核心问题：1. **主要终点的数据基础（pass1）**：24 周 MAGE 仅 114/184（62%）可用，每组 57 例，而统计节声称按全分析集纳入全部随机患者，表内分母与之冲突；无缺失机制说明、无插补、无敏感性分析，45 名完成试验者无 24 周 CGMS 的原因也未交代。同时"covariance pattern model"的基线校正结果从未在表中出现，只

6. **Distinct Pituitary-Adrenal Responses to Hypoglycemia in Type**（Endocrinology and metabolism (Seoul, Korea)，2026）— 全文批判，评级 低，结论未明示。
   核心问题：

7. **Role and mechanisms of ferroptosis in cognitive impairment: **（International journal of molecular medicine，2026）— 全文批判，评级 中，可引用。
   核心问题：**问题 1（第一遍，重要）：检索过程全部缺席，172 条文献的选取不可复核。** 无数据库、无检索式、无截止日期、无纳入排除标准、无命中与筛选数量；文末仅记"SG conducted the literature search"（p.23），单人完成检索、撰写与制图，无第二人复核与仲裁。综述的说服力首先来自"是否穷尽且可复现"，此处无从判断。
