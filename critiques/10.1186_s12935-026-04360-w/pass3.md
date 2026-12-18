# FGD3 作为预后与免疫生物标志物：泛癌分析
证据基础：**非全文批判（仅摘要+元数据）**（*Cancer Cell International*，2026；DOI: 10.1186/s12935-026-04360-w）

## 第三遍：写作、报告规范与可复现性

### 一篇没有数字的结果段
Results 通篇是定性描述："varies across tumors"、"inversely correlates with CNV and methylation"、"suggests a role in immunosuppression"。没有一个 HR、相关系数、P 值或样本量。泛癌研究的可读性恰恰依赖数字的排列——哪种瘤种强、哪种弱，读者必须能从摘要一眼看出层级，此处只能看到修辞。

### 句法与术语的具体问题
"Experimental validation demonstrated that FGD3 knockdown suppresses…" 之后紧跟 "Experimental downregulation of FGD3 significantly reduces…"，同一件事在 Results 中说了两遍；后一处 "experimental downregulation" 属冗余表述，方法与工具（siRNA/shRNA/CRISPR）本可一语道明。方法段的 "Bioinformatics and molecular docking predicted interactions with anticancer drugs" 中，"predicted interactions" 与"对接"并非同义，应明确是配体-受体结合预测还是药物敏感性关联分析。此外，"inversely correlates with copy number variation" 表述含混：表达与 CNV 的相关需要一个可计算的量（如基因水平 GISTIC 值与表达的对数比），摘要未界定。

### 报告规范的缺位
肿瘤预后标志物研究应循 REMARK 一类清单：报告病例来源与纳排、标志物检测与判读、 cutoff 的确定方式（数据驱动还是文献预设）、多因素模型全貌、以及独立的验证集。本文摘要四项皆无。TCGA 数据的二次分析还需说明数据版本与下载日期，否则同一"泛癌"在不同版本下结果不可复现。

### 可复现性
统计软件与版本、基因集库版本、随机种子、代码仓库——均"无法核实（需全文）"。公共数据库分析的最大优势是任何人可重跑，前提是代码可得；若仅以"数据来自 TCGA/GTEx"作答，复现成本将高到实际不可复现。

### 摘要未交代（报告与可复现类）
- 数据版本与获取日期；
- 代码或分析流程可得性；
- 图表内容与补充材料；
- 基金与利益冲突、作者贡献；
- 伦理（TCGA/GTEx 的豁免说明）；
- 敲低实验的细胞株鉴定与支原体检测。

以上均无法核实（需全文）。

DeepSeek
