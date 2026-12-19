# 用血池 CT 衰减推算的合成心肌细胞外容积分数鉴别心力衰竭的可行性（*The International Journal of Cardiovascular Imaging*，2026）
证据基础：全文（*The International Journal of Cardiovascular Imaging*，2026;42:465–474；DOI: 10.1007/s10554-026-03628-6）

## 第三遍：写作、报告规范与可复现性

### 这是一项诊断准确性研究，却没有按 STARD 报告

STARD 要求交代的条目里，至少五处缺失。参试者流程：两个队列各排除多少人、排除理由、最终纳入是否连续，全文无一处数字，仅以图 1 的"design of the study"示意。参考标准：HF 由谁依据什么标准判定、判定者是否对 ECV 结果设盲，未写。测量盲法：派生队列写了"blinded to all clinical information"，验证队列只字未提。不确定结果：ROI 无法放置、图像质量不足的病例如何处理，未写。时间间隔：HCT 与 CT 的间隔只写"within 24 h"，未给中位数与分布。这些条目不是形式问题，它们决定 0.82 这个数字能被信任到什么程度。

### 表 3 缺了最该有的两列

表 3 列出 AUC、Cutoff、Sensitivity、Specificity、Precision、F1 Score、Accuracy，没有 AUC 的 95% 置信区间，也没有与参照指标比较的 P 值。Precision 与 F1 在诊断研究中很少使用，它们的价值取决于患病率（本样本 64/120 = 53%，远高于临床人群），把 F1 放在表里会让读者误以为这是一个分类器性能评估。表 2 的"P2 = 0.987"未在表注说明对应哪种检验（方法段写重复测量 ANOVA 或 Friedman），也未说明四个指标是否为同一批人的配对测量；若是配对，Nemenyi 与 Bonferroni 的选择会影响结论。

### 一个不可能出现在真实数据里的标准差

表 1 的 NT-proBNP：HF 组 3953.08 ± 516.04 pg/mL，非 HF 组 280.53 ± 58.11 pg/mL。前者均值近 4000 而标准差只有 516（变异系数 13%），后者均值 280、标准差 58——而非 HF 组的纳入条件恰恰是 NT-proBNP < 300，若均值 280、SD 58，则约三分之一的人会超过 300，与纳入标准直接冲突。这两行的数值要么是标准误而非标准差，要么是录入错误。同一张表里 LVEF、LDH、hs-TnT 的离散度都在合理范围，问题集中在 NT-proBNP 一行；表注只写"Data following a normal distribution are presented as means ± standard deviations"。

### 图注承担不了图的功能

Fig. 1 只有"The design of the study"七个词，没有两阶段的人数、时间窗与排除项。Fig. 2 的图注倒是详细，给出了示例患者的 HU 值与换算结果（LV 42.4 HU、HCT 38.6%、cECV 37.87%、sECVLV 35.95%），这是全文唯一可以手工复核的计算，值得肯定；但同一图注里出现"(A, Jiangsu Province)"这样显然被截断的残留文字。Fig. 3 的图注两句话，没有拟合方程；Fig. 5 的图注只有"Correlations between the four types of ECV fractions and left ventricular ejection fraction"，没有 r 值与样本量。

### 数字与单位在正文里不齐

摘要与结果写 cECV "36.83 ± 5.75 vs. 30.34 ± 4.88"，未标单位（应为 %），而同一段后文 sECV 又带 %；表 2 的表头同样无单位。正文称"a cutoff value of 32.16% for cECV enabled the differentiation of heart failure with a sensitivity of 0.81"，只报敏感度不报特异度，特异度 0.71 要在表 3 里才找到，而这一段是读者最可能只读的部分。DeLong 在摘要写"Delong test"，方法段写"DeLong test"，同一名词两种拼法。参考文献里 ref 2 的标题把 fibrosis 拼成"fbrosis"，ref 9 的作者列表出现"Andrew, Lin"这样的断行错误。

### 一条被用来支撑物理机制的错误引用

讨论在解释三个采血点衰减差异时写"Variability in attenuation values can arise from partial volume effects, flow dynamics, and contrast distribution heterogeneity in these vascular compartments [23]"。ref 23 是 Miller 等 2025 年关于 18F-FDG 心脏 PET/CT 检测心脏结节病的 AI 定量研究，与 CT 血池衰减的物理成因无关。这类错配会让读者无法追溯"部分容积效应"这一解释的原始依据，也使"三个部位可任选"的结论失去物理层面的支撑。

### 数据、材料与伦理披露

Data availability 写"No datasets were generated or analysed during the current study"——对一篇分析了 207 + 120 例患者影像与实验室数据的原始研究，这句话明显是模板残留，与事实相反；它同时意味着没有承诺提供任何个体数据或测量值。伦理为单一批件 KY-2022-018-02，覆盖回顾性派生队列与前瞻性验证队列；文中仅写"written informed consent was obtained from validation cohort participants"，回顾部分的知情同意豁免未作说明。资助为红基会项目 XM_LHJY2022_05_34，无企业资助；但第二作者单位是 GE HealthCare 中国 CT 影像研究中心，设备亦为 GE 平台，文中未就这一关系作任何说明。

### 无法核实（需补充材料）

- 两个队列的入选与排除人数；
- 验证队列的测量者与盲法；
- HF 参考标准的判定者与判定规则；
- AUC 的置信区间与 cutoff 的选取方法；
- NT-proBNP 一行是 SD 还是 SEM；
- 图 3 的拟合方程与样本量；
- 是否有个体水平差值数据；
- 派生队列知情同意豁免的依据；
- 作者与设备厂商关系的说明；
- 是否存在补充材料（文中引用了 Supplementary Table S1、S2）。

DeepSeek
