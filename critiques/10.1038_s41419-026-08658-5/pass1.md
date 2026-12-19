# KAT5 介导的乙酰化增强 OTUB2 对 HASPIN 的去泛素化并促进乳腺癌进展（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:411；DOI: 10.1038/s41419-026-08658-5）

## 第一遍：研究方法与统计

### 28 对配对样本被当作两组独立样本比较

"Patients and materials"段写"Twenty-eight paired BC and adjacent tissue samples"，图 7A 的免疫印迹按 N1–N28 与 T1–T28 逐例排列，图 7B/C 是同一批样本的配对箱线图；统计段却明确写"unpaired two-tailed Student's t test"。配对设计用非配对检验，会忽略个体间差异这一最大的方差来源，把配对资料的自由度从 27 抬到 54，P 值系统性偏小。图 7D 的 HASPIN 与 OTUB2 相关分析用线性回归，未说明是 Pearson 还是 Spearman、是否做了正态性检验。若改为配对 t 检验或 Wilcoxon 符号秩检验，图 7B/C 的显著性水平需要重算。

### 组织芯片的判读规则与切点都没有定义

方法写蛋白表达由"two independent observers"评分，"scored by multiplying the intensity and percentage scores"，但没有给强度与百分比的分级标准、没有给两位观察者的一致性（kappa 或 ICC）、也没有给高/低表达的切点如何确定。图 7F/G 的 Kaplan-Meier 只用"high and low OTUB2 and HASPIN protein expressions"分组，未报 HR、95%CI、随访时间、number at risk，也没有做多因素 Cox（年龄、分期、分级、ER/PR/HER2）。一份 130 例的商业组织芯片若不含分子分型，乳腺癌的异质性足以让"高表达预后差"变成亚型构成的替身。

### 核内相互作用的 Co-IP 没有排除核酸介导

HASPIN 与 KAT5 都是染色质相关蛋白，OTUB2 也进入细胞核（补充图 S1E 的共定位显示在核内）。所有 Co-IP 的裂解与孵育流程都没有 benzonase 或核酸酶处理，也没有用溴化乙锭或高盐洗脱对照；这种情况下两个 DNA 结合蛋白在免疫沉淀中共沉是完全可能的假阳性。图 1H–L 的 exogenous 与 endogenous Co-IP 均未展示每次 IP 的 IgG 对照（只有图 1G 的 IP-MS 给了 IgG），input 也只在一部分面板出现。GST pull-down（图 1M）用纯化的 GST-OTUB2 与来自细胞的 Myc-HASPIN，可部分弥补，但 Myc-HASPIN 仍是细胞裂解物，不能排除桥接蛋白。

### "体外"去泛素化体系里没有一个是纯化蛋白

方法写"His-Ubi and Myc-HASPIN were co-transfected in HEK-293T cells … immunoprecipitation with anti-Myc affinity magnetic beads to enrich HASPIN protein. HA-tagged OTUB2 and its C51S mutant were isolated from HEK-293T cells using anti-HA magnetic beads"，随后在含 1 mM DTT、1 mM MgCl₂ 的缓冲液中 37 ℃ 反应 2 h。底物与酶都来自细胞免疫沉淀，缓冲液中没有 ubiquitin aldehyde、PR-619 或 NEM 抑制共沉淀的内源 DUB，因此"OTUB2 直接切除 HASPIN 上的泛素链"这一结论仍可能混入其他去泛素化酶的作用。真正的最小体系应是重组 OTUB2（或至少高纯度）加体外泛素化的 HASPIN，并以 Ub-AMC 测活性；此外文中未做反应时间梯度，无法证明切割是酶促而非孵育过程中的非特异解离。

### 两个关键位点的鉴定都停在"预测 + 泛素/乙酰化泛抗体"

泛素化位点来自 PhosphoSitePlus 的预测：K462、K470、K483、K584、K618、K664、K768 逐一做 K→R，只有 K618R 降低多泛素化（补充图 S2A–C）。乙酰化位点同样来自数据库，图 6B/C 用抗泛乙酰赖氨酸抗体（anti-AcK）做 IP 后再印迹 HASPIN。两处都没有质谱鉴定修饰残基（HASPIN 的泛素化应见二甘氨酸残基，乙酰化应见 +42 Da 的质量偏移），也没有位点特异抗体。K→R 同时取消该赖氨酸上所有可能的修饰（泛素、乙酰、甲基），K→Q 也只是模拟，无法区分"乙酰化增强结合"与"该位点不再被泛素化从而改变构象"。

### 剂量与时间参数大面积缺失

方法写 OTUB2 以"different doses"转染，但未给质粒量或梯度；CHX 处理只写"after CHX treatment"，浓度与时间点全部从略，而图 2I–K 正是半衰期比较的依据；MG132 有 10 μM、6 h；TSA、NAM 与 NU-9056 均无浓度与处理时长（图 6D/E、补充图 S5K）；pegcetacoplan 与 XAV939 之类的旁证药除外。缺少这些参数，图 2 与图 6 的"稳定化"与"乙酰化增强"都无法被独立重复，也无法判断是否落在药物的非特异区间。

### 动物实验的分组、盲法与雌激素依赖被略过

"each group was randomly assigned to six mice"是全文唯一的随机化描述，没有方法、没有盲法、没有人道终点与肿瘤上限（只写"at the indicated endpoints"）。MDA-MB-231（1×10⁷/mL，200 μL PBS）用于皮下与尾静脉，MCF7 用于另一组皮下成瘤（图 4L–N）；MCF7 是雌激素依赖型，常规异种移植需补充雌二醇才能稳定成瘤，方法段既未提缓释雌片也未提卵巢切除或去势，图 4L–N 的成瘤率与瘤重因而缺少解释。尾静脉转移实验只给肺转移结节的 H&E，未说明切片层数、结节计数规则与是否盲法，也没有活体成像确认。

### 统计段把卡方写成了比较均值的方法

统计段写"The comparison of means between two groups covered Chi-squared and unpaired two-tailed Student's t test"。卡方检验用于分类变量的构成比，不用于均值比较；同段"one-way ANOVA-post-hoc pairwise analysis"也未指定事后检验的类型与多重比较校正方式。全文有数十个面板，没有任何一处做族错误率控制，而图 4–6 的多组比较（如 shCtrl、Sh#1、Sh#2、Sh#1+HASPIN）正是最需要校正的结构。

### 无法核实（需补充材料）

- 28 对样本的配对 t 检验或 Wilcoxon 结果；
- 组织芯片的评分分级、切点来源与两位判读者一致性；
- 每次 Co-IP 的 IgG 对照与核酸酶处理情况；
- 去泛素化反应的时间梯度与内源 DUB 抑制剂对照；
- HASPIN 泛素化与乙酰化位点的质谱鉴定；
- CHX 的浓度与取样时间点；
- TSA、NAM、NU-9056 的浓度与处理时长；
- 体内实验的随机化方法、盲法与人道终点；
- MCF7 移植是否补充雌二醇；
- 肺转移结节的计数规则与切片层数；
- 多组比较的事后检验类型与校正方式。

DeepSeek
