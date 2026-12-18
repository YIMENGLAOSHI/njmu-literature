# 胃腺癌三基因免疫特征预测免疫治疗获益的生物学一致性（Discover Oncology，2026）
**非全文批判（仅摘要+元数据）**

## 一、题名承诺"预测免疫治疗获益"，但无一名接受免疫治疗的患者

数据来自 TCGA 与 GSE26942 两个公共队列，均为手术切除、治疗信息以化疗为主的历史队列。所谓"immunotherapy benefit"完全由 TIDE、PD-L1/MDSC/T 细胞功能签名与 pRRophetic 的计算推断构成，没有一例 ICI 用药记录与疗效随访。摘要结论已加"hypothesis-generating""require validation in treatment-annotated cohorts"的限定，但题名"predictive of immunotherapy benefit"未同步降格，这仍是最容易被误引之处。

## 二、"immune signature"名不副实，实为增殖/基因组稳定评分

XRCC2、NUSAP1、ZWILCH 无一属于免疫基因（细胞因子、趋化因子、抗原呈递、检查点分子等）。三者的共同生物学是细胞周期与 DNA 修复。以免疫基因集为入口、经 PPI 扩张与表型相关模块筛出的基因，最合理的解释是它们标记了增殖活跃度——而增殖本身同时与总生存、与 CIBERSORT 推定比例、与 TIDE 分数相关。因此 IRGPI 与"免疫微环境"的关联很可能由增殖这一共同原因驱动，属混杂而非机制。

## 三、"modest discrimination"掩盖了近乎无效的判别

AUC 0.55 意味着该评分几乎无法区分既定时间点的生存状态。在胃癌已有分期、Lauren 分型等较强预测因子的背景下，0.55 不具备增量价值。外部队列 0.63 尚可讨论，但摘要未给两队列的基线风险分布与校准曲线，无法判断 0.63 是否只反映分期构成差异。

## 四、可支持的结论边界

可支持：在 TCGA-GAC 中构建的三基因评分与总生存存在统计学关联，判别力弱；在 GSE26942 中有方向一致的弱分层信号。不可支持：预测免疫治疗获益、反映肿瘤免疫微环境、构成"biologically coherent immune signature"。CIBERSORT 的三簇与 pRRophetic 的药敏推断更应被当作假设生成工具，而非治疗提示。

## 摘要未交代

两队列的治疗构成与随访完整度、TIDE 与 pRRophetic 的输入矩阵与阈值、三簇 TME 的生存差异幅度、外部验证的校准结果——均无法核实（需全文）。

DeepSeek
