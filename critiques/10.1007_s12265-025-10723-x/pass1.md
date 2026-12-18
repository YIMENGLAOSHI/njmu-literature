# 单细胞转录组揭示外周血 T 细胞—血小板聚集体对冠状动脉易损斑块的诊断价值（*Journal of Cardiovascular Translational Research*，2026）

证据基础：全文（*Journal of Cardiovascular Translational Research*，2026;19:6；DOI: 10.1007/s12265-025-10723-x）

## 第一遍：研究方法与统计

### 三例患者、六个重复：样本单位被当成患者

方法首段的写法值得逐字引用："we collected six peripheral blood samples (two replicates per patient) from ... three patients"（Clinical Sample Collection，txt L165–167），对照组为 15 例公共数据来源的健康人。随后所有细胞比例比较（Fig. 1d、Fig. 2d、Fig. S2c）都以这 6 份样本为单位做 Wilcoxon 检验，等于把同一患者的技术重复当作独立观测，自由度被凭空放大三倍。同页还写"Because the study wasn't an RCT design, it did not have the inclusion/exclusion criteria, and there was no clinical sample size calculation"（L168–172）——把观察性研究等同于"非 RCT 因而无需纳排标准"，这是设计层面的概念错误；三例 VP 是如何确诊的（OCT？IVUS？造影？）也没有任何定义，结局变量的测量效度因此悬空。

### TPA 与异型双细胞在转录组上不可分

全文的枢纽是把 PPBP/PF4 与 CD3D 共表达的细胞簇（PBMC_C18）判为 T 细胞—血小板聚集体（Fig. 3a–e，L468–483）。但 scRNA-seq 中真实黏附的聚集体与建库时形成的异型双细胞在表达谱上高度相似，而作者的唯一去双细胞手段 DoubletFinder（L205–206）主要针对同型双细胞，对低比例异型双细胞的灵敏度有限。判别需要独立证据：流式检测 CD3⁺CD41⁺ 双阳性事件、显微成像、或柠檬酸/EDTA 解聚对照。摘要与正文均无此设计，因果链最脆弱的一环没有实验支撑。

### 批次与来源混杂只用一句话带过

病例为本院新鲜样本，对照来自 GSE139324（n=6）、GSE149689（n=4）与 10X 平台（n=5）（L174–185），三个来源的建库化学、血小板污染水平、保存方式各不相同。文中对批次的全部论证是"we found no significant batch effects in the data (Fig. S1a)"（L386、L423），既未给 kBET/LISI 等量化指标，也未做留一数据集（leave-one-dataset-out）敏感性分析。血小板黏附比例对样本处理方式极为敏感，这一混杂与主结论方向一致，无法排除。

### 多重检验、阈值与统计描述的缺项

细胞簇与疾病的关联用 Fisher 精确检验，判据为 p<0.05 且 OR>1（L219–225），在 41 个主簇、21 个 T 亚簇上逐簇检验而未提 FDR；DEG 阈值 |FC|>1.5 且 p<0.05 同样未控 FDR（L254–259）；CIBERSORT 对 LM22 用 Student t 检验（L249–252），与总方法段的 Wilcoxon 不一致。Statistical Analysis 一节仅写"Wilcoxon test ... p<0.05"（L353–357），与研究实际使用的 Fisher、t 检验、DESeq2、GSEA、bootstrap 全部不符。

### 共表达网络的参数与检验未交代

hdWGCNA 部分给了软阈值 6 与 scale-free R²>0.8（L299–306），但决定结果稳健性的三项均缺失：metacell 的分组方式与每组细胞数（hdWGCNA 对方差估计高度敏感）、模块合并的相异度阈值、以及模块特征基因与"斑块不稳定"表型做 Spearman 相关时的样本单位（细胞还是患者）与多重校正（8 个模块）。若以细胞为相关单位，n 达万级，任何微小相关都会显著，"六个模块与 VP 相关"因此不构成证据。

### 机器学习链条的终点错配与乐观偏倚

训练集 GSE59867，验证集 GSE62646 是"14 例稳定 CAD vs 28 例 STEMI"（L333–337）——用 STEMI 充当易损斑块的代理，与"斑块易损性"这一目标构念并非同一件事。三个算法（Boruta 28、SVM-RFE 22、LASSO 11，L528–533）取交集得到 5 个基因，但没有嵌套交叉验证，特征选择在全样本上完成，训练集 AUC 0.94（L553–555）必然偏乐观；两个外部集 AUC 0.733 与 0.622（L559–562）已经暴露了这一点。

### 无法核实（需补充材料）

Table S1 的患者与对照基线、Table S2 的公共数据集清单、Table S3 的模块通路、Fig. S1–S4 的批次评估与 ROC 细节，均不在正文，无法核实。

DeepSeek
