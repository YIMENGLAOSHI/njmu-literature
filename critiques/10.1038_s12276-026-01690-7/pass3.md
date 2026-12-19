# VAP1 通过使能肌成纤维细胞中的 PDGFR 信号促进心脏纤维化（*Experimental & Molecular Medicine*，2026）
证据基础：全文（*Experimental & Molecular Medicine*，2026;58:1284–1296；DOI: 10.1038/s12276-026-01690-7）

## 第三遍：写作、报告规范与可复现性

### 对照 ARRIVE 2.0，随机化、盲法与样本量依据三项缺失
方法只说"8–10-week male mice"，未交代如何分配到 sham 与 TAC、如何分配到溶媒与 PXS 组；超声测量、PSR/Masson 判读、图象定量是否盲法没有一句；每组 4 只（sham）与 7 只（TAC）的依据未给。死亡与剔除也未报告——TAC 模型的早期死亡率通常不低，缺这一项会直接影响对效应量的判断。

### 取材时间在方法与图注之间不一致
方法写"The mice were sacrificed 6 weeks after the surgery"，而图 1c–f 的图注写"MKL1ΔΜF mice and MKL1f/f mice were subjected to TAC … and sacrificed 4 weeks after the procedure"。图 3、4 的流程示意没有给出时长。若 MKL1 相关的四张图确实取材于第 4 周而其余为第 6 周，那么不同图之间的纤维化程度不能横向比较。

### 统计符号与组数不匹配
图 3、4 的图注写"one-way analysis of variance with post hoc Scheffe's test"，但这两张图包含四个组（两种基因型 × sham/TAC），且核心比较是交互项；图 6 的图注写"Student's t-test"而该图有对照、TAC＋溶媒、TAC＋PXS 等多组。同一条统计描述反复出现于不同结构的数据上，读者无法判断每个 P 值从哪个模型来。

### 公共数据给了登记号，自己新产生的数据反而没有
图 5j 用到的两套蛋白组学数据标注了 PXD026582 与 PXD028101，并给出链接，这是规范的写法；但本研究的 RNA-seq（图 1a、5a）与免疫沉淀质谱（图 5f–i）没有任何登记号，数据可得性只写"available upon reasonable request"。同一篇文章里两种标准并存，说明作者知道该怎么做。

### 对公共数据集的描述与所引文献不符
正文写"PXD028101 … was derived from heart tissues of patients with HF caused by ischemic and non-ischemic dilative cardiomyopathy"，而所引文献 35（Huang 等，*Pharmacogenomics Personalized Medicine* 2021）标题为"a clue from **serum** proteomics"。血清与心肌组织的蛋白丰度不可直接互换，这一处若属误引，图 5j 交集的生物学含义需要重新解释。

### 讨论的推测层层叠加，缺少与数据的对应
从"K567 可能落入 VAP1 活性口袋"到"H2O2 可能氧化 SHP-2"到"NFAT 可能位于 VAP1–PDGFRβ 下游"，连续出现"it is tempting to speculate""it is reasonable to propose""it is equally plausible""we contend"。四段推测没有任何一个被本文的实验检验，也没有相应的补充实验计划；对读者而言，这些内容与结果段的距离过远。

### 术语与图注的精度问题
图 6g、6h 的图注写"Interventricular septum thickness"与"Inferior posterior wall width in diastole"，正文用 IVSd 与 IVPWd，而图 3、4 写作"interventricular posterior wall at end-diastolic dimension"。同一测量在三处三种叫法；"inferior posterior wall"并非常规超声术语。此外正文出现"VAP1 ranked top (by Pp-value)"这类排版遗留。

### 数据、材料与伦理披露
伦理为南京医科大学实验动物伦理批号 IACUC-2109008-1，并声明符合 Directive 2010/63/EU 或 NIH 指南，披露方式规范。细胞来源清楚（HEK293 CRL-1573、人原代心肌成纤维细胞 CC-2904、原代小鼠成纤维细胞自备），但未报告支原体检测与细胞系鉴定；人原代细胞未给供体信息与伦理豁免依据。新产生的组学数据未登记，是本文可复现性最薄弱的一环。资助列了五项国家自然科学基金与多项省市级项目。

### 无法核实（需补充材料）

- 动物分组、随机化与盲法的实施记录；
- TAC 术后死亡与剔除的例数；
- 图 1c–f 的实际取材时间（4 周或 6 周）；
- 每个 P 值对应的统计模型与比较结构；
- 本研究的 RNA-seq 与质谱原始数据（无登记号）；
- PXD028101 究竟是血清还是心肌组织来源；
- 细胞系的 STR 鉴定与支原体检测记录；
- 人原代心肌成纤维细胞的供体信息与使用许可；
- PXS-4728A 的给药途径、频次依据与药代数据；
- 羟脯氨酸的单位与归一化方式；
- 图像采集参数与定量软件版本；
- 补充图 1–6 的完整内容。

DeepSeek
