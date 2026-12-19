# 苏格兰全年龄组呼吸道合胞病毒与人偏肺病毒住院负担比较：一项回顾性分析（*Infectious Diseases and Therapy*，2026）
证据基础：全文（*Infectious Diseases and Therapy*，2026;15:2477–2489；DOI: 10.1007/s40121-026-01402-8）

## 第三遍：写作、报告规范与可复现性

### 对照 STROBE 与 RECORD，缺失条目集中在流程图与缺失数据

本文使用常规收集的链接数据，除 STROBE 外还应依 RECORD 扩展声明报告数据清洗、编码算法与链接质量。逐项看：STROBE 条目 6（纳入排除流程）无流程图，只在正文叙述了排除"routine"入院与 day case；条目 12（缺失数据）未说明民族缺失 851 例（6%）与 SIMD 缺失 68 例的处理；条目 13（参与者特征）表 1 齐备，但未给每季的分层人数；RECORD 要求的编码清单被推给补充材料 S1，读者需外部文件才能判断纳入范围。作者在讨论中给出的局限性相当坦诚，但局限段落不能替代上述报告条目。

### 表 1 与表 2 的算术是自洽的，这一点值得肯定

表 1 的 RSV 各年龄组 5,025＋4,295＋1,665＋367＋310＋304＋758＋1,083 恰为 13,807，性别 6,488＋7,319、民族 9,920＋3,036＋851、SIMD 五档加缺失 3,653＋2,955＋2,544＋2,540＋2,047＋68 亦均为 13,807；hMPV 一列同样逐项相加为 2,491。表 2 的百分比（57%、10%、14%、15%、64%、<1%、2%、1% 对 26%、28%、27%、21%、3%、25%、3%、1%）全部可由分母复算。对一项以计数为核心的研究，这种自洽是基本要求，本文做到了。

### 但表 1 的表头与正文措辞留下了可核对性问题

表 1 表头写"RSV (13,807) hMPV (n = 2491)"，一侧有"n ="一侧没有；表注说明"brackets indicate the percentage of the total cases reported in each column"，但年龄百分比的分母是 13,807 与 2,491，而 ICU/CFR 的分析又改用四个粗年龄组，两套分母未在同一处说明。正文写"accounting for only about 20% of admissions in individuals aged > 5 years"，而表 1 的组段是 5–17 岁，应为"≥5 years"；按 2,822/13,807 计算实为 20.4%，措辞与数字需对齐。

### 图 1 与图 2 的自明性不足

图 1 的图注只有一句"Extrapolated incidence rate ratios (IRRs) … by age group and season in Scotland"，未说明点的形状与颜色对应哪一季、误差线是 95% CI 还是其他、纵轴是否对数刻度、参考线是否画在 1 处；正文又说"IRR estimates … with 95% CI, and p values are provided in Supplementary Material S10"，把关键统计量全部移出主图。图 2 为月度病例数的时间序列，未标注各季的起止、检测量变化或 2020 年 3 月封控的时间点，而这些正是解读 2020/21 季紊乱的必要背景。

### 术语："burden"在标题、摘要与结论中指向三个不同概念

标题的"Hospital Burden"读起来像经济或床位负担；摘要的"hospital burden"实际指住院例数；讨论的"burden of severe outcomes"指 ICU 与死亡；结论又限定为"laboratory-detected disease"。同一词在四处承载四种含义，读者很难确定本文究竟测量了什么。若按惯例，"burden"应包含住院率、住院日、ICU 日与费用，本文没有费用与床位日数据，标题改为"Hospitalisation burden"或"Clinical outcomes"更准确。

### 利益冲突与资助的披露是充分的，但建议的归属需更清楚

Funding 写"supported by AstraZeneca plc. AstraZeneca plc also funded the journal's Rapid Service fees"；Conflict of Interest 逐人列出，Harish Nair 的资助、咨询费、讲课费与董事会席位（GSK、Sanofi、Icosavax/AstraZeneca、Pfizer 等）写得非常具体，这在同类论文中属于高标准的披露。问题在于摘要结尾的政策建议（"targeted immunisation in infants and older adults could … reduce hospital admissions"）与资助方的商业利益存在方向一致，文中未加"作者观点、不代表资助方"之类的说明，也未讨论疫苗产品适用范围与本文数据的时间窗（2017–2023，早于 2024 年 9 月接种计划）之间的距离。

### 数据可得性与可复现性

Data Availability 说明个体数据因 PBPP-HSC 批准与安全平台限制无法公开（批号 2223-0019），这一限制真实且合理；但未说明是否有代码、聚合数据表或分析脚本可共享，也未给外推算法的可执行描述（细节放在补充材料 S4、S5）。对一篇以"外推计数"为主结果的研究，外推公式、洛锡安阳性率表的构造方式与平滑处理必须可复现，否则图 1 无法被独立重建。建议至少公开聚合到年龄×月×board 的计数表与 R 脚本。

### 数据、材料与伦理披露

伦理与患者同意部分写得规范：PBPP-HSC 批准号、去标识数据、通过 PHS 与 NHS Scotland 隐私声明告知患者，符合英国常规数据研究的治理要求。数据链接由 eDRIS 在 National Safe Haven 内完成，并引用文献 15 说明苏格兰链接系统质量，这一链条完整。尚未交代的是：SMR01 与 ECOSS 链接的成功率、未匹配记录的处置，以及 SICSAG 中 ICU/HDU 记录的覆盖年份（2020/21 季 ICU 数据是否完整），这些都会影响 ICU 率的分子。

### 无法核实（需补充材料）

- 是否提交 STROBE/RECORD 清单；
- 各季各年龄组的检测量与阳性率；
- 外推公式与洛锡安阳性率表的构造细节；
- SMR01–ECOSS–SICSAG–NRS 的链接成功率；
- SICSAG 在 2020/21 季的覆盖完整性；
- 民族与 SIMD 缺失值的处理；
- 分析代码或聚合数据表是否可共享；
- 政策建议与资助方关系的说明。

DeepSeek
