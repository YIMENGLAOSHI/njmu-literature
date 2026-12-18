# 下颌空间三角框架量化下颌偏斜的结构与位置特征：一项回顾性诊断准确性研究（The spatial mandibular triangle framework for quantifying structural and positional features of mandibular asymmetry: a retrospective diagnostic accuracy study）
**证据基础：非全文批判（仅摘要+元数据）**
**期刊/年份**：Clinical Oral Investigations，2026 ｜ **DOI**：10.1007/s00784-026-07188-w ｜ **本遍范围**：写作/报告规范/可复现性

## 结构合规，条目合规性存疑
摘要采用 Objectives–Materials and methods–Results–Conclusions–Clinical relevance 五段式，符合该刊体例，阅读动线清楚，方法段的信息密度也高于同类摘要。但若以 STARD 2015 对照，至少缺四项关键报告：受试者流程图（416→399 的排除原因已给，但缺纳入来源与时间窗）、参考标准判读者的资历与盲法、阈值是预设还是数据驱动（摘要写了 exploratory，属加分，但仍需说明选择规则）、以及无法判读病例的处理。

## 数值报告的规范性
结果段只给两个 AUC 点估计与两个阈值，未给任何置信区间。诊断准确性研究的核心不确定度来自 CI 而非点估计，尤其当样本 399 例、阳性 273 例时，AUC 的 CI 直接决定“0.932 与 0.961 是否有实质差别”。此外，“at the 95% specificity criterion”与“at the 95% sensitivity criterion”分别只固定了一侧，另一侧数值缺失，读者无法重建四格表；交叉验证仅以“consistent cutoff ranges”表述，未给区间。

## 术语与定义
题名中的 “Spatial Mandibular Triangle” 在方法段被称为 “simplified SMT”，由三点构成，实质是“以颏点相对双侧髁突中心连线的关系”定义平面几何；题名未体现“简化”，读者易预期一个完整三角网格模型。两个指数被称 “dimensionless”，但未给定义式，且百分号基准（占何参照长度）不可读——读者无法判断 2.9% 是相对下颌宽度、三角周长还是半侧差。

## 语言与表述
整体清晰、时态一致，术语首次出现均有全称；“expert-concordant classifications” 这一自造表述需要一句解释（是“两位专家一致”还是“与专家共识一致”？）。结论段 “promising” 与 “internal validation” 的使用是规范的学术 hedging，值得保留。

## 可复现性
标志点定义、软件与版本、代码、原始数据与测量脚本均未出现在摘要中，无法核实（需全文）；亦未见注册或伦理审批号信息（无法核实，需全文）。若要让他人复算 SMAI/PMAI，至少需公开三点坐标提取规则与归一化分母，否则“无量纲指数”只是不可复现的私有度量。
DeepSeek
