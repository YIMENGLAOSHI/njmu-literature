# 运动经 POU2F2–SPOCD1–PI3K/AKT 轴抑制肺腺癌细胞增殖并诱导凋亡（*Clinical and Translational Oncology*，2026）
证据基础：全文（*Clinical and Translational Oncology*，2026;28:3774–3789；DOI: 10.1007/s12094-026-04273-0）

## 第三遍：写作、报告规范与可复现性

### 对照 ARRIVE 2.0，动物实验的伦理与设计条目成片空缺

伦理栏只给出"Ethics Committee of Nanjing First Hospital, Nanjing Medical University (NMUL2210205)"，从编号看是人体标本的审批，动物实验的 IACUC 批号全文未见。ARRIVE 要求交代的条目中至少七项缺失：样本量依据（为何第一批 6 只、第二批每组 3 只）、随机化载体（"randomly divided"未说明方法）、盲法（瘤径测量与 Ki67 计数）、人道终点与最大瘤径限制、饲养条件与每笼动物数、运动依从性的客观指标（是否记录跑动距离/时间、有无剔除不跑的小鼠）、以及麻醉与安乐死方式（仅写"euthanized on Day 30"）。跑台参数给到了 17 m/min、60 min/天、6 天/周、坡度 0°，并写明每 15 天校准设备，这部分是本文方法学中最扎实的一处。

### 文献 25 是 OCT1/2/3 转运体综述，被用来支撑 POU2F2 在胃癌肝癌高表达

讨论原文："Elevated POU2F2 expression has been reported in several malignancies, including gastric and liver cancers [25]"。而文献 25 为 Jonker 与 Schinkel 2004 年发表于 *JPET* 的"Pharmacological and physiological functions of the polyspecific organic cation transporters: OCT1, 2, and 3 (SLC22A1-3)"，讲的是有机阳离子转运体 SLC22A2，与转录因子 POU2F2（OCT2）同名异实体。真正支撑胃癌的是文献 24（Wang 等，*Gut* 2016，POU2F2 网络促进胃癌转移）。同名缩写造成的引文错配，在"OCT2"这一词上格外容易误导读者，应在文中首次出现处明确"POU2F2/OCT2 为转录因子，非 SLC22A2 转运体"。

### 文献 21 研究的是 POU2F1，且正文未见引用

参考文献 21 为"Exercise training attenuates angiotensin II-induced cardiac fibrosis by reducing POU2F1 expression"（*J Sport Health Sci* 2023）。这篇是全文最接近"运动调控 POU 家族"的先例，却与本文的 POU2F2 不是同一基因；同时按正文的引用序列（[20] 之后直接跳到 [22]），该条在文中并未被引用。要么补引并说明 POU2F1 与 POU2F2 的区别，要么删除。参考文献 21 的空置也是期刊校对应当拦下的问题。

### RNA-seq 做了却没有数据登记号，差异基因阈值也未交代

图 S1 的依据是运动鼠与安静鼠肺组织的 RNA-seq，结果段只写"revealed differential gene expression profiles. Among the downregulated genes, POU2F2 … was identified"，没有测序平台、reads 数、比对率、差异分析软件、|log2FC| 与 FDR 阈值，也没有给出差异基因总数与 POU2F2 的 rank。Data availability 写"All data generated or analyzed during this study are included in this published article and its supplementary information files"，未提供 GEO/SRA 编号。对一段承担"筛选起点"功能的组学数据，这样的披露使 POU2F2 是"筛选得到"还是"预设候选"无法分辨。

### 伦理与知情同意两栏自相矛盾

人体标本段写"The study protocol was approved by the hospital's Ethics Committee, and written informed consent was obtained from all patients"，而文末"Consent to participate"与"Consent for publication"两栏均填"Not applicable"。若确已取得书面知情同意，应在此处如实填写；若使用豁免，则应在正文说明豁免依据并删除"written informed consent was obtained"一句。此外，三例标本的采集年份、是否为手术切除新鲜标本、剩余组织使用是否在原始同意范围内，均未交代。

### 构建体名称在方法与图注之间不一致

方法只描述了两类操作：以慢病毒 shRNA（sh-POU2F2-1/2/3、sh-SPOCD1-1/2/3，GenePharma）建立稳定敲低，以及用 pcDNA3.1-SPOCD1 或空载体（Obio）做瞬时过表达。图 2 图注却写"transfected with plv-NC or plv-POU2F2-1/2"，plv 载体的来源、构建方式、是否稳定株、筛选抗生素浓度在方法中均无对应段落。另有多处细节缺位：polybrene 写作"when applicable"而未给浓度，puromycin 未给工作浓度，Lipofectamine 3000 的质粒与试剂比例未给。

### 图表自洽性与图注独立性

图 1c 的图注声称展示"Elevated POU2F2 protein expression"，但方法部分的免疫组化段落只描述了 Ki67 抗体的染色流程，读者无法得知 POU2F2 用的是什么抗体、什么修复条件。图 4b 的条件写作"SPOCD1 knockdown with AKT activator SC79, SPOCD1 knockdown with PI3K inhibitor LY294002, and respective controls"，"respective controls"指溶剂对照还是空载体对照未明，SC79 与 LY294002 的浓度在任何位置都没有出现（这是可复现性上最硬的一处缺失）。图 1e 写"Representative images and quantification are shown"但未说明统计标注方式；图 6 的 rescue 只做了 HCC4006 一株，图注未说明为何不含 Calu-3。

### 术语、缩写与语言

题目与摘要使用"POU2F2-SPOCD1-PI3K/AKT axis"，正文讨论却多处改用"putative exercise-regulated POU2F2–SPOCD1 axis"，并未给出两者关系。结论段出现"Our study demonstrated … the POU2F2-SPOCD1-PI3K/AKT singling axis"，"singling"应为"signaling"。候选基因写作"PEX14, BAI2, SPOCD1"，"BAI2"不是标准 HGNC 符号（黏附类 GPCR BAI2 或 BAIAP2 均有可能），应给出 Ensembl/NCBI 基因 ID 以免歧义。此外"Fig. 1 … f,POU2F2 knockdown"、"e–f,TUNEL"等图注排版缺空格，属编辑层面的瑕疵。

### 数据、材料与伦理披露

资助信息为江苏省高校哲学社会科学研究一般项目（2025SJYB0272）与南京市浦口区卫生健康人才发展中心（PWK2022-3）。一项以分子肿瘤学为主体的研究由哲学社会科学项目资助，本身不构成问题，但资助方与研究内容的关系宜在文中说明，以免读者误判经费来源与研究方向的一致性。材料共享方面，shRNA 序列、引物序列、启动子突变体的具体碱基替换、ChIP-qPCR 引物均未提供，这些恰是他人重复图 3 与图 4 所必需的最小信息集。总体看，本文图表设计完整、机制链条覆盖了转录调控的三个层次（结合、激活、功能回补），但可复现性受制于材料清单与数据登记的缺位。

### 无法核实（需补充材料）

- 动物实验的伦理批号与 ARRIVE 关键条目；
- 肿瘤组织 RNA-seq 的原始数据与处理流程；
- POU2F2 免疫组化抗体、评分方法与三例患者信息；
- shRNA 靶序列、qPCR 引物、启动子突变体的替换碱基；
- SC79 与 LY294002 的浓度与处理时长；
- plv-POU2F2 载体的构建与筛选流程；
- 各体外实验的重复次数与独立实验轮次；
- 资助方与研究内容的关系说明。

DeepSeek
