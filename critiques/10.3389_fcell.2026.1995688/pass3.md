# 单细胞与机器学习整合识别胰腺导管腺癌转移相关干性程序及 BHLHE40–SNAI1 调控连接（*Frontiers in Cell and Developmental Biology*，2026）
证据基础：全文（*Frontiers in Cell and Developmental Biology*，2026;14:1995688；DOI: 10.3389/fcell.2026.1995688）

## 第三遍：写作、报告规范与可复现性

### 方法学书写罕见地细，细到可以复算参数

fastCNV 的版本号与 Git commit、topNGenes 7000、windowSize 150、thresholdPercentile 0.01、aggregFactor 15,000 因未触发聚合分支而"inactive"、JASPAR 矩阵号 MA0464.2、ComBat 的 par.prior = TRUE（第 3–4 页）——这种参数级交代在同类 Frontiers 论文里几乎见不到，Supplementary Table S3 还记录了脚本与安装版本。就"读者能否重跑"而言，这一步做到了多数论文做不到的程度，值得单独肯定。

### 但自有测序数据没有存档

Data availability 写的是"included in the article/Supplementary Material, further inquiries... to the corresponding authors"（第 19 页）。本文有 BHLHE40 过表达细胞的 bulk RNA-seq、DESeq2 差异分析（第 5 页），按 Frontiers 与主流期刊政策应提交 GEO/SRA 并提供登录号。没有登录号，Figure 9A 的六上十四下差异基因无法复算，也无法核对其与 TCGA 交集的具体基因。补充材料里只有图，没有表达矩阵。这是可复现性上最实质的一处空缺。

### 预测模型缺 TRIPOD 类报告要素

MLSS 是一个预后预测模型，但全文没有模型公式、没有各基因系数、没有基线生存函数、没有校准曲线、没有 C-index 的具体数值（只有 Figure 4A 的热图配色）、没有时间依赖 AUC 的数值（只有 Figure 5A–E 的曲线）、没有决策曲线，也没有按 TRIPOD 或 TRIPOD+AI 清单逐条报告。切点来源（surv_cutpoint）只写函数名不写版本与参数。对想复用该评分的读者来说，这些缺失使模型停留在"图上的漂亮分组"。

### 图表规范：图注优于正文

Figure 3A/3B 图注明确写出两个分母与"each cluster is the denominator"（第 10 页），Figure 6A 图注说明星号是名义 P 而 FDR 在附表（第 14 页），Figure 8H 图注写明每组 10 只、每个点是一只小鼠（第 16 页）——图注的严谨程度明显高于正文叙述，读者若只读正文会高估结论。Figure 3D 以 cluster 2 为参照对另外六簇逐一做细胞层面 Wilcoxon，未提多重性处理；Figure 8H 用 t 检验处理含零的计数，图注照实写了，但方法选择本身不妥。

### 统计报告的不一致

P 值写法在文内混用"P < 2.22 × 10⁻¹⁶""P = 9.83 × 10⁻⁵""P = 0.0042"，阈值表述在 Methods 是"Values below 0.05 were used as the nominal significance threshold"（第 6 页），星号体系却是四档。免疫基因段落给出均值与差值却不给标准差或置信区间（第 12 页），读者无法判断 0.289 与 −0.289 这种对称数值究竟有多少信息量。ssGSEA 的组间差（如 0.0281）配 P = 7.75 × 10⁻¹¹，效应量与显著性严重不匹配。

### 术语与标题的层级

正文反复使用"stem-like""stemness-associated"并明确否认功能性干性（第 18 页），术语纪律良好；但标题的"identify a metastasis-associated stemness program"、摘要的"constitute a larger fraction"与正文的"pooled-cell proportions...not patient-level estimates"（第 10 页）不在同一限定层级。Discussion 连续三段以"do not establish / do not permit / should not be interpreted"收尾，自我限定密度过高，反而挤压了机制解释的篇幅，建议把限定语集中到 Limitations，正文各段落保留一句即可。

### 试剂、序列与抗体信息不全

免疫印迹只列靶点（BHLHE40、SNAIL、CD44、SOX9、OCT4、β-actin），无克隆号、货号、稀释比（第 5 页）；shRNA 未给序列与条数，无法判断是否单序列敲低、是否存在脱靶；细胞系只写 STR 鉴定与支原体检测，未给鉴定时间与比对数据库。这些缺口不影响主结论方向，但直接决定第三方能否重复体外部分。

### 伦理、归属与声明

动物实验给出机构批号 YX-Z-2024-033-01（第 19 页），人源部分说明使用公共数据故豁免审查，处理合规。五名作者同属一家医院，无资助、无利益冲突声明与内容一致，无异常。作者贡献中 JZ 同时标注 Methodology 与 Supervision、TS 标注 Software 但无 Formal analysis，与实际分工（生物信息与实验分列）略有出入，属小疵。Supplementary Table S3 的"provenance"式记录提示分析流程可能借助脚本自动采集环境信息，与"未使用生成式 AI"的声明不冲突，但建议在 Methods 说明该记录方式。

### 无法核实（需补充材料或原始数据）

Supplementary Table S1–S3 的完整数值、Figure 5A–E 的 AUC 数值、模型系数与校准、bulk RNA-seq 原始数据与登录号、抗体与 shRNA 明细、各样本细胞数分布，均无法核实。

DeepSeek
