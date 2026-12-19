# 组蛋白乳酸化驱动的反馈环路调控嘧啶代谢促进口腔癌变（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:316；DOI: 10.1038/s41419-026-08580-w）

## 第一遍：研究方法与统计

### 两套组学都没有可用的对照与重复

CUT&Tag 的方法段只写"sequentially incubated with primary and secondary antibodies against H3K18la"与 pA-Tn5 同步孵育，没有 IgG 对照、没有 input 对照、没有生物学重复，也没有外源 spike-in 用于归一化；正文却用它得出"H3K18la was enriched in the promoter regions of numerous genes"并做 KEGG 富集。RNA-seq 更单薄："DOK cells were treated with oxamate (20 mM) for 24 h and gathered for RNA-seq"，只有一个细胞系、一个剂量、一个时间点，未说明重复数；随后报出"upregulated 1497 genes and downregulated 1334 genes"。没有重复的差异表达分析无法估计组内方差，DESeq2 一类工具的离散度估计在此不成立，这 2831 个基因的列表以及建立其上的 KEGG 富集只能视为描述性排序。

### 四个数据集的交集选基因，没有任何阈值

图 4E 声称把 CUT&Tag、RNA-seq、GSE181919 与 TCGA-OSCC 四个基因集重叠后"10 genes were selected"。四套数据的筛选阈值分别是多少（CUT&Tag 的 peak 强度与距离启动子的范围、RNA-seq 的 log2FC 与 P/FDR、单细胞数据集的差异标准、TCGA 的相关或表达标准），文中一概未给。交集大小对阈值极其敏感，先把阈值调到能剩下十个基因、再从中挑出 TK1，属于事后选择；"TK1 has been reported to function as an oncogene"这句理由也说明选择并非由数据唯一决定。

### 三组比较在方法里找不到对应的检验

统计段列出的方法只有"Student's t test"（连续变量）、"χ2 test or Fisher's exact test"（分类变量）、ROC、Kaplan-Meier 与 Spearman。但图 1E（正常/OLK/OSCC 三组乳酸含量）、图 1G–I（三组 IHC 评分）、图 3C/E/F/H–J（对照、2-DG、oxamate 三组）、图 5C（三组 qPCR）都是三组比较。三组用两次 t 检验会抬高族错误率，用一次 t 检验则无从下手；方法段没有任何 ANOVA 或非参数替代，读者无法知道这些图的星号是怎么来的。

### ROC 定切点、同一队列做生存，没有外部验证

统计段写"Receiver operating characteristic curves were used to determine the optimal cutoff values for high and low gene expression"，随后用同一批 TCGA-OSCC 样本按该切点做 Kaplan-Meier（图 5B，P = 0.007；补充图 4，LDHA，P = 0.049）。切点由结局变量优化后再用于同一队列的结局比较，属于典型的信息泄漏，P 值与风险比都会偏乐观；没有独立队列、没有嵌套交叉验证、也没有用预设切点（如中位数或三分位）复算。LDHA 的 P = 0.049 在优化切点下尤其经不起复算。

### 4NQO 模型的给药窗口决定了它测不到"预防形成"

36 只雌性 C57BL/6 小鼠饮水中给 4NQO（100 μg/mL）16 周，第 17 周随机分为三组（每组 12 只），腹腔注射 2-DG、oxamate（各 500 mg/kg）或溶媒，每周两次，第 20 周末处死。也就是说致癌物暴露已经结束、癌前病变已经形成之后才开始给药，全程只干预 3 周。这个设计能回答"已形成的病变在 3 周内是否逆转或停止进展"，回答不了"是否阻断癌变发生"。摘要"blocked the formation of precancerous lesions and OSCC"与设计不符（这一点在第二遍展开）。

### 抑制剂的剂量、暴露与毒性评估都不足以支撑安全性表述

体外用 2-DG 4 mM、oxamate 20 mM 处理 24 小时。2-DG 在此浓度下不仅抑制己糖激酶，还干扰 N-连接糖基化，引起未折叠蛋白反应；oxamate 20 mM 远超其抑制 LDH 的常规浓度，还会影响转氨酶与线粒体代谢。体内 500 mg/kg 腹腔注射每周两次，未测血糖、乳酸、体重与摄食，也未测血清 ALT、AST、BUN、肌酐；"HE staining revealed that the glycolysis inhibitors exhibited no significant hepatorenal toxicity"仅凭肝肾脏器切片，无法排除功能性肝肾损伤。补充的 NaLa（乳酸钠）回补未设 pH 与渗透压对照，而培养基酸化本身即可改变组蛋白修饰与增殖。

### 乳酸化抗体一支多用，没有特异性验证

Pan-Kla 与 H3K18la 抗体同时用于免疫组化（图 1G、图 3G）、免疫印迹（图 1J、图 2C）、CUT&Tag（图 4A）与 ChIP-qPCR（图 4G）四种应用，方法段只说"antibodies used are listed in Table S2"，主文未给克隆号、货号与稀释度。抗泛乳酸化抗体的已知问题是与乙酰化赖氨酸的交叉反应，规范做法包括乳酸化/乙酰化肽段竞争、H3K18ac 平行印迹、总 H3 内参与去乳酸化酶（HDAC1–3）处理对照；本文一项都没有做，也没有在乳酸化被抑制时同时展示 H3K18ac 是否不变。核心读数的化学基础因此未经检验。

### 细胞身份、培养条件与临床队列的匹配全部缺位

方法只写"HN4 and HN6 … were provided by the Chinese Academy of Sciences"、"HSC3, CAL27 and UPCI-SCC-154 were obtained from ATCC"、"DOK cells were generously provided by Prof. Cheng Bin"，全文没有任何 STR 鉴定、支原体检测或传代次数的声明。临床队列为 30 例正常、30 例 OLK、30 例 OSCC，未说明三组在年龄、性别、吸烟饮酒、部位上的匹配情况，未给 HPV 状态，也未说明"normal tissue"取自何种手术（是否存在邻近癌组织的场效应）。表 S1 承担了临床信息，主文未列任何基线特征。

### 无法核实（需补充材料）

- CUT&Tag 的 IgG 与 input 对照、重复数与 peak calling 参数；
- RNA-seq 的生物学重复数、比对与定量流程、差异分析所用软件与阈值；
- 四数据集交集时各自的筛选阈值；
- 三组比较所用的具体检验与多重比较校正；
- ROC 切点的确定方式（Youden 指数还是其他）及是否有独立验证集；
- 4NQO 组在 17–20 周内的体重、摄食与死亡数；
- 2-DG 与 oxamate 的血糖、血乳酸与肝肾功能指标；
- NaLa 的浓度、pH 与渗透压对照；
- Pan-Kla 与 H3K18la 抗体的克隆号、批次与特异性验证图；
- ChIP-qPCR 的 input 归一化、IgG 对照与非靶区域引物；
- 各细胞系的 STR 图谱与支原体检测记录；
- 30/30/30 队列的基线特征表与 HPV 检测方法。

DeepSeek
