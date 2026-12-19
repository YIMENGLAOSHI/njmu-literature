# TPTE：一个睾丸特异的 PTEN 家族成员，通过合成 PI(4,5)P₂ 驱动精子发生（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:378；DOI: 10.1038/s41419-026-08614-3）

## 第三遍：写作、报告规范与可复现性

### 结构域示意图把 PBM 注成"光生物调节"

图 2A 是 PTEN、TPTE、TPTE2 的结构域示意图，图注写"TM, transmembrane segments; PBM, photobiomodulation; PDZ, PSD-95/Dlg/ZO-1 (PDZ) binding motif"。光生物调节（photobiomodulation）是低强度激光治疗领域的术语，与磷脂磷酸酶的结构域毫无关系；此处的 PBM 应为 PI(4,5)P₂ 结合基序（PI(4,5)P₂-binding motif）。同一句图注里把 PBM 与 PDZ 结合基序并列，进一步说明这是拼写或检索错误而非排版问题。读者若按图注理解结构域，会得到完全错误的蛋白架构，而这张图正是"TPTE 属于 PTEN 家族、具有磷酸酶域"这一论证的起点。

### 三处引用与所支撑的论断完全无关

方法段"Phylogenetic analysis"写进化树"was constructed using the neighbor-joining method with a bootstrap of 1000 by MEGA11 software [51, 52]"，其中文献 52 是"Genetic variability of E6 and E7 genes of human papillomavirus type 58 in Jingzhou, Hubei Province"——一篇 HPV 变异研究，与 MEGA 建树无关。方法段"HEK293T, a widely used cell line for biochemical studies [31–33]"所引三篇分别是热休克蛋白 90 与睾丸特异激酶、绒螯蟹 PIWI 与 Wnt、MOS 双等位突变与女性不孕，没有一篇是 HEK293T 的方法学文献。讨论中"Excessive activation of AKT Ser473 phosphorylation was reported to inhibit the expression of the MRN complex in colon cancer cells [39, 43, 44]"，文献 39 的条目写作"Oncogene. 2018;25:427–38"，而 Oncogene 2018 年的卷号是 37，卷期年三者不自洽，且该文主题是 AKT 经 p70S6K 下调 MRE11，不含 RAD50。

### 蛋白组学的"原始数据在补充材料"不可能成立

DATA AVAILABILITY 全文只有一句"All the raw data of proteomics are available in supplementary information"。TMT 定量蛋白组学的原始文件是数十 GB 的 Thermo .raw，期刊补充材料既无容量也无格式支持；规范做法是存入 ProteomeXchange/PRIDE 并给出 PXD 编号，同时提供 MaxQuant 的 parameter 文件与 proteinGroups 表。本文给出的是"Appendix Table S2"里的一张差异蛋白表，无法据此重算 FDR、检查缺失值处理或复现火山图（图 6C）。

### 两个公共数据集被重分析，却没有样本与图的映射

方法写"RNA-seq data were obtained from the published studies by Tang et al. (GSE190752) [26] and Willems et al. (GSE200680) [27]"，随后用 nf-core/RNAseq（v3.14.0）、STAR（v2.6.1d）、Salmon（v1.10.1）与 DESeq2（v1.44.0）处理。工具版本写得相当完整，但缺少三项关键信息：GSE190752 中哪些样本进入 OA 组与 NOA 组（n = 3 对 3）、GSE200680 中 KS/SCO/TA 各 5 例的具体样本号、以及 DESeq2 的设计公式与是否做了批次校正。没有这三点，图 1G/H 的三个基因比较无法复现，作者"TPTE 下降最显著"的判断也无从核验（三基因之间是否做过检验也未说明）。

### 基因型鉴定与关键阴性验证全部推给附录

正文写"Genotyping PCR and DNA sequencing of the mice showed that the knockout mice exhibited a 32-bp deletion (Fig. 3A, B), resulting in frameshift mutations (Appendix Figure S1A, B)"，qRT-PCR 的转录本检测在"Appendix Figure S1C"，附睾大体与附睾/体重比在"Appendix Figure S2"。一篇以基因敲除小鼠为核心的论文，把移码证据、转录本降解证据与器官大体表型全部放在附录，正文只保留一句"presumably degraded via the nonsense mediated decay pathway"。"presumably"说明作者自己也没有直接证据；对 32 bp 缺失是否真的产生无义介导降解，应给出转录本测序或至少 5′/3′ 两对引物的 qPCR 结果。

### 伦理与动物报告条目只有一句话

动物段写"All animal experiments were approved by the Animal Experimentation Ethics Committee of Nanjing Medical University"，没有批号、没有批准年份；全文未出现 ARRIVE，也未说明随机化（交配配对、取材批次如何分配）、盲法（精子计数、畸形判读、TUNEL 计数、电镜判读是否盲）、样本量依据与人道终点。生育力实验持续 5 个月、涉及多轮交配，笼位分配、雌鼠重复使用与幼仔处理都需要交代。相比之下，本文在试剂与仪器上给了相当详细的货号（如 P-3908、Z-P045、A113-01），说明作者有能力写细，动物部分的信息缺失并非写作习惯所致。

### 前言的自述与所引文献互相拆台

引言写"Kawai et al. showed that deficiency of TPTE could affect the distribution of PI(4,5)P₂ in the mouse sperm tail, and impair mouse sperm hyperactivation after capacitation [23]. However, the enzyme activity and function of TPTE in spermatogenesis are still not known"。既已引述该文报道的分布与功能表型，再说"功能完全未知"在逻辑上不自洽；合理的表述应是"其在减数分裂与精子形成中的具体作用未明"。同一段还把 PTEN 描述为"a well-known PI(3,4,5)P₃ phosphatase to produce PI(4,5)P₂"，而 PTEN 的经典功能是去除 PIP₃ 的 3-磷酸，产物为 PI(4,5)P₂ 只是该反应的必然结果，写成"以产生 PI(4,5)P₂ 为目的"会误导读者对酶学方向的理解。

### 数据、材料与伦理披露

可复现性的正面之处：小鼠来源（C57BL/6 背景、同窝野生型对照）、饲养条件、基因型引物序列、细胞分离方案（STA-PUT、elutriation 的流速与转速）、PIP₂ 抗体货号（Echelon Z-P045，克隆 2C11）、磷脂底物货号（P-3908）与磷脂酶检测试剂盒（K-1500）都写得具体，其他实验室可以照做；蛋白组学与多糖体梯度的仪器参数也基本完整。缺口在于：蛋白组数据无公共库编号；两个公共数据集无样本映射；基因型与转录本验证被移入附录；动物伦理与 ARRIVE 条目几乎空白；精子计数与畸形率的测量学参数（单位、计数下限、判读者）缺失。这些都属于不需要新实验即可补齐的内容，却是独立复核的必要条件。

### 无法核实（需补充材料）

- 动物伦理批号与批准年份；
- 随机化与盲法的具体执行方式；
- GSE190752 与 GSE200680 的样本号与分组映射；
- DESeq2 的设计公式与批次处理；
- 蛋白组学的 PRIDE 编号与 MaxQuant 参数文件；
- 转录本水平的移码与 NMD 证据；
- 脱靶检测或第二个等位基因品系；
- "Appendix"系列图表与正文编号的对应关系；
- 文献 39 的准确出处（卷期年）；
- 文献 52 与建树方法的对应关系；
- 图 2A 中 PBM 的准确定义；
- 精子计数单位与每次分析的条数下限。

DeepSeek
