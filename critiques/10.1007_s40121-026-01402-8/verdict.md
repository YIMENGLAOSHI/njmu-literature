# 苏格兰全年龄组呼吸道合胞病毒与人偏肺病毒住院负担比较：一项回顾性分析（*Infectious Diseases and Therapy*，2026）
证据基础：全文（*Infectious Diseases and Therapy*，2026;15:2477–2489；DOI: 10.1007/s40121-026-01402-8）

## 结论汇总

**三条核心问题**

1. **摘要的"严重度相当"与本文自己的点估计方向相反，且严重度指标根本没有做统计检验（第二遍发现，最要害）**：结果段原文写"Across nearly all age groups (except 5–17 years), point estimates for ICU admissions … and in-hospital CFRs were higher among hMPV than RSV"（ICU 率 RSV 0.12%–13.68% 对 hMPV 0.34%–19.66%；CFR 0.01%–2.82% 对 0%–3.19%），方法又明确"formal statistical comparisons … were not performed"。在没有非劣效界值、没有检验的情况下，"comparable disease severity"把"无法判定"读成了"没有差异"，而这一句最容易被后续综述与政策文件当成等效证据引用。
2. **只有阳性检测结果、没有检测总数，IRR 只能依赖一套强假设的外推，而主图恰恰用的是外推计数（第一遍发现，最要害）**：方法写"Only positive test results were available; data on negative tests or the total number of tests performed were not available"，且各 board 检测政策不明；图 1 为"Extrapolated incidence rate ratios"，实测数据的同一分析被放进补充材料 S9。讨论自承"RSV may have been more consistently tested than hMPV"，即两个病毒的检出概率本就不等，比值的方向与幅度都受检测强度支配。
3. **零计数层被整层剔除、分析单位为住院 episode 而非患者，两处都使 95% CI 偏窄（第一遍发现，重要）**：方法写"Strata with zero … admissions were excluded"，而零计数恰出现在比值最极端的层（2020/21 季 18–49 岁与 50–59 岁无 RSV），剔除后比值被拉向 1；同时"All analyses were conducted at hospital admission (episode) level"，28 天洗脱只合并检测、不合并住院，同一患者的多次入院重复计数，Poisson 回归未做聚类校正。

**可信度评级与判断**

评级：**中**。判断：**可以引用其描述性流行病学数据——2017/18–2022/23 六季苏格兰实验室确诊 RSV 相关 RTI 住院 13,807 例（0–5 月龄 5,025 例，36%）、hMPV 2,491 例（6 月–1 岁 28%、2–4 岁 18%、≥75 岁 14%）；两病毒重症指标随年龄上升、≥75 岁 CFR 最高；疫情前 RSV 季起始更早、持续约 3 个月，hMPV 季起始更晚、常超过 4 个月；2020/21 季两病毒均明显紊乱。不宜引用"两病毒严重度相当"、任何绝对发病率或"负担"数字，也不宜把本文基线直接用于评估 2024 年 9 月启动的 RSV 接种计划的效果。**

理由：本文的数据基础在同类研究中属上乘——全国住院、实验室、ICU 与死亡四套数据按去标识标识符链接，PBPP-HSC 批准（2223-0019）与安全平台分析流程清楚，表 1 与表 2 的全部计数与百分比都可复算，作者对检测偏倚、合并症缺失、共感染未分析等局限的陈述相当坦诚，甚至明确写出结论应理解为"laboratory-detected disease rather than true disease burden"。这些是加分项。压低评级的是三处结构性缺陷：一是没有检测分母，导致"负担"无法从"检出"中分离，主图又建立在外推之上；二是零计数层剔除与 episode 级分析使区间估计偏窄；三是严重度"相当"的判断既无检验也无界值，且与自身点估计方向相反。作为流行病学描述可引用，作为负担量化与政策基线则需降级。

**无法核实清单**

- 各 health board、各年龄组、各季的检测总数与阳性率；
- 被剔除的零计数层数量及其对合并 IRR 的影响；
- 同一患者多次入院的分布与聚类校正结果；
- 外推前后 IRR 的具体差异与驱动因素；
- 0–5 月龄与 6–11 月龄发病率的分母构造；
- bootstrap 的重抽样单位、次数与区间方法；
- SMR01–ECOSS–SICSAG–NRS 的链接成功率与未匹配比例；
- SICSAG 在 2020/21 季的覆盖完整性；
- 民族缺失 851 例（6%）与 SIMD 缺失 68 例的处理；
- 同时携带两种病毒编码的病例是否为共感染；
- 2020/21 季 18–59 岁"零 RSV"的检测背景。

**最关键的三条修改建议**

1. **把"comparable severity"改为方向性描述并给出界值**：摘要与结论改写为"hMPV 的 ICU 与 CFR 点估计在多数年龄组高于 RSV，但各组事件数少、未做正式检验"，若坚持等效判断，需预设非劣效界值（如 CFR 绝对差 <0.5 个百分点）并给出对应的区间；同时把方法中"未检验"的理由与摘要措辞对齐。
2. **补报检测分母并明确主分析口径**：至少提供各 board、各年龄组、各季的送检数与阳性数（或阳性率），说明外推与实测两套结果何者为主、差异来源；对被剔除的零计数层作敏感性分析（Firth 惩罚回归或零膨胀模型），并在患者层面做聚类稳健方差。
3. **修正报告与措辞**：把年龄组"6 个月–1 年"改为"6–11 个月"并补 12–23 月龄的归属，表 1 表头统一加"n ="并说明两套分母，图 1 补注误差线含义与参考线、图 2 标注各季起止与检测量，标题的"burden"改为"hospitalisation burden"或"clinical outcomes"，并把摘要的政策建议标注为作者观点、说明其与资助方的关系及 2017–2023 数据窗与 2024 年接种计划的时间距离。

DeepSeek
