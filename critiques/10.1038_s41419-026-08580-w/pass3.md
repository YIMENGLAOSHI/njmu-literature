# 组蛋白乳酸化驱动的反馈环路调控嘧啶代谢促进口腔癌变（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:316；DOI: 10.1038/s41419-026-08580-w）

## 第三遍：写作、报告规范与可复现性

### 摘要把公共单细胞数据的再分析写成了"本研究开展"

摘要第二句为"CUT&Tag, scRNA-seq, ChIP-qPCR, and rescue experiments were conducted to explore the potential molecular mechanism"，方法段的实际做法是"scRNA-seq data of OLK tissues (n = 4) and primary OSCC tissues (n = 10) were obtained from the GSE181919 dataset"。作者没有产生任何单细胞数据，只是重分析了公共数据集。把再分析写成"were conducted"会让读者误以为样本来自本研究队列；同一段的"rescue experiments"指的是 TK1 过表达逆转 oxamate 的表型，也不是对 H3K18la 位点的遗传学回补。两处措辞都拔高了证据的来源层级。

### 同一句话在相邻两行重复出现

结果部分"Downregulation of TK1 inhibits the Wnt signaling pathway through RhoA"一节中，"We then identified DEGs between the TK1high and TK1low groups."连续出现两次，一字不差。紧接其后的 GO 分析结果因此读起来像对两批不同数据做的分析。这类复制粘贴痕迹出现在论证链条的转折处，会直接影响读者对该段数据处理是否只做了一次的判断；同段还有"Fig. 7C"被用来支撑 Rho GTPase 家族的通用介绍，而该面板是 TK1high/TK1low 上皮细胞的 UMAP，二者不对应。

### 图 7 的面板编号与图注互相错位

图 7 的图注写"GTP/GDP ratios were subsequently measured using mass spectrometry (B, C)"，但同一图注把 A 描述为"Diagram illustrating the GTPase cycle"，B、C 在正文中被引用为"could be rescued by TK1 overexpression (Fig. 7A, B)"。按图注，A 是示意图而非数据；按正文，B 是救援实验的结果。两种读法不可能同时成立。图 7D 的 RhoA pull-down 又缺 GTP-RhoA 与总 RhoA 的并列表述，读者无法核对归一化方式。图注本应能独立读懂，此处连面板归属都无法确定。

### 308 例与 30 例这两个数字没有来历

图 5A 的图注写"TK1 mRNA levels in normal (n = 30) and OSCC (n = 308) tissues were analyzed using the data from TCGA-OSCC cohort"，图 5B 的生存分析同样标注 n = 308。TCGA 头颈鳞癌（HNSC）约有 500 例肿瘤与 44 例癌旁组织，如何筛出 308 例"OSCC"、又如何得到恰好 30 例正常上皮，文中没有任何筛选条件（部位、病理分级、是否有转移、是否去除HPV阳性病例）。若这 30 例其实来自作者自己的队列，那么图 5A 就是把两个平台的数据放在同一张图上比较，缺少批次说明。

### 组学数据没有存放地址

DATA AVAILABILITY 写"All data relevant to this research, whether generated or analyzed, are provided in this manuscript and its supplementary information"。本文产生了 CUT&Tag 与 RNA-seq 两套测序数据，按期刊与领域惯例必须存入 GEO 或 SRA 并给出登录号；补充信息无法承载 FASTQ、peak 文件与 count 矩阵。没有登录号，图 4A–E 的 peak 分布、差异基因列表与 KEGG 富集均不可复核，而这正是"TK1 是 H3K18la 靶基因"这一核心主张的起点。

### 人类与动物实验都没有给出审批号

ETHICS APPROVAL AND CONSENT TO PARTICIPATE 只写"This study was approved by the ethics committee of the Affiliated Hospital of Stomatology, Nanjing Medical University"与"approved by the Institutional Animal Care and Use Committee of Nanjing Medical University"，两个主体都没有批号与年份。同一期刊同期的其他论文普遍给出 IACUC 编号与动物设施许可证号，本文的缺失属于可轻易补齐的疏漏。此外，30 例正常、30 例 OLK、30 例 OSCC 的取材方式、知情同意的取得过程、以及 OLK 患者是否后续进展为 OSCC 的随访，均未在正文出现。

### 表格只装了一个变量，判读者一致性也没有

表 1 的标题是"Relationship between p53 status and H3K18la protein levels in patients with OSCC"，全表只有 p53 阳性/阴性两行与一个 Fisher 精确检验的 P 值（<0.001）。一份 30 例的 OSCC 队列通常应报告年龄、性别、部位、T 分期、分级、吸烟饮酒与 HPV 状态，本文把这些全部放进表 S1，主文一个都没有。方法段写"Two pathologists independently evaluated the immunohistochemical staining results"，但没有给两位判读者的一致性（kappa 或 ICC），而 H3K18la 的 SI 又被用于中位数二分（SI = 8.5），判读差异会直接改变分组。

### 术语、缩写与优先权表述

全文用"Nala"指代乳酸钠，首次出现时写作"after Nala treatment"，没有定义，也没有与"L-lactate""sodium lactate"统一；"P53"与"p53"在同一篇内混用；"2–ΔΔCt"的上标排版错位；图 3 的图注"Error bars, mean ± SD"未说明每组动物数（方法给 n = 12），而这一数字是判断 4NQO 实验效能的关键。讨论中三处"for the first time"（组蛋白乳酸化促进 OSCC 发生、H3K18la 激活 TK1、乳酸化调控嘧啶代谢的机制）没有任何检索策略或文献计量支撑，属于无法核验的优先权声明。

### 数据、材料与伦理披露

可复现性上做得较好的部分：临床队列的样本量在每张图注中重复给出（30/30/30），IHC 的评分规则（阳性比例 0–4 分乘强度 0–3 分）写得可以直接照做，siRNA 与 shRNA 序列、ChIP-qPCR 引物都放入表 S3，动物实验的给药剂量（500 mg/kg）、频次（每周两次）与时间窗（第 17–20 周）清楚。缺口集中在三处：其一，两套测序数据无登录号，使最核心的组学证据不可复核；其二，人源与动物实验均无审批号，临床基线信息被整体移入补充材料；其三，抗体表（表 S2）虽存在，但主文未给克隆号与稀释度，读者无法判断 IHC 与 CUT&Tag 用的是否为同一支抗体、效价是否适配四种应用。

### 无法核实（需补充材料）

- CUT&Tag 与 RNA-seq 的 GEO/SRA 登录号；
- 308 例 TCGA-OSCC 子集与 30 例正常样本的筛选条件；
- 人源样本与动物实验的伦理批号与年份；
- 两位病理医师对 H3K18la、TK1、p53 判读的一致性统计；
- 表 S1 中的完整临床病理特征；
- Pan-Kla 与 H3K18la 抗体的克隆号与批次；
- 图 3 每组的实际动物数与死亡数；
- 摘要所述 "rescue experiments" 的具体设计；
- "for the first time" 三处声明的检索依据；
- Nala 的化学形式、浓度与配制方法。

DeepSeek
