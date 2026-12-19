# 高龄作为反复种植失败患者子宫内膜容受性危险因素：交集转录组分析与基因验证（*Frontiers in Cell and Developmental Biology*，2026）
证据基础：全文（*Frontiers in Cell and Developmental Biology*，2026;14:1904991；DOI: 10.3389/fcell.2026.1904991）

## 第三遍：写作、报告规范与可复现性

### 样本量在摘要、方法、结果之间三套并存

摘要："included 254 women with RIF who underwent evaluation of ER"；方法：排除院外 IVF-ET 11 例、后相期 7 例后"236 eligible"；结果与转录组：聚类筛选后"n = 194"。三个数字分别对应入组、可分析、进入测序，但正文从未用一句话把它们串起来，Table 1 的 186+50 也恰好等于 236 而非 194。读者无法判断临床关联分析用的是哪一套样本，也无法复算任何一张表。报告规范的首要要求是样本流程图与数字闭合，这里没有做到。

### 图注与正文的 GO/KEGG 标注互换

Figure 2 图注写"(D) Gene Ontology enrichment…(E) KEGG pathway enrichment"，正文写"KEGG analysis revealed enrichment in cytokine–cytokine receptor interaction…（Figure 2D）"与"Gene Ontology analysis showed…（Figure 2E）"；Figure 3 同样出现 D/E 互换。两处系统性错位说明图注未与正文核对。对于以富集分析为主要结果的文章，图和文指向不同的分析类型，读者无法判断哪一张才是作者真正想表达的。

### 引文与作者名错误密集

"Historically, Noyes et al. (2019) first introduced histological criteria for evaluating ER in the 1950s"——把 1950 年代 Noyes 的工作标为 2019 年文献，年份与史实冲突；"Ruiz-A and lonso, 2021" 作者名拼写残缺；正文同时出现 "Baston-Buest" 与 "Baston-Bust" 两种拼法；"He, 2021""Xu, 2025""Zhao, 2023""Craciunas, 2021" 等单姓引用缺少 initials，与前文体例不一致。此类错误虽小，但在一个依赖文献定位的领域会直接妨碍溯源。

### 富集结果中的"alcoholic liver disease"未被讨论

年龄组 KEGG 富集列出"alcoholic liver disease pathways"，与子宫内膜容受性毫无生物学关联。这类条目通常来自免疫球蛋白/核糖体基因集的非特异富集，是富集分析假阳性的典型信号。作者既未解释，也未做去冗余或背景校正，反而在讨论中只挑免疫相关条目展开——这属于结果的选择性叙述。同理，"viral protein interaction with cytokine and cytokine receptor"在两处富集里反复出现，也应被视为基因集重叠的提示而非独立发现。

### 报告规范与可复现性缺口

未提供 STROBE 清单、未报告缺失数据、未给样本量估算依据（无论临床关联还是验证队列 5 vs 5）；qRT-PCR 缺引物效率与 ΔΔCt 明细；RNA-seq 只给 DESeq2 版本与"ChromGo 平台"，没有比对、计数、批次校正与差异分析的完整参数；数据虽存于 OMIX（controlled access）但无分析代码。Figure 1 流程图在文本层无法读出具体数字，需依赖图像。对一篇宣称"提供分子证据"的论文，这些缺口使独立复现几乎不可能。

### 语言与表述习惯

全文反复使用"may indicate""may be associated with""suggest"，本意是谨慎，但用在 Results 中描述富集结果时（"GO analysis may indicate that…"）会造成"结果不确定"的误读——结果本身是确定的计算结果，不确定的是解释。摘要与讨论中的措辞又明显强于结果（"provide a rationale""confirmed"），形成"结果弱、结论强"的落差。

### 无法核实（需补充材料）

254/236/194 的样本流程图与数字闭合；Table 1 的实际分析样本；图 2、图 3 的 D/E 面板内容；Noyes 引文的真实出处；"Baston-Buest/Bust"的正确拼写；富集分析所用背景基因集与去冗余方法；验证队列的取材与处理流程；分析代码——本批判依据可见 PDF 无法核实。

DeepSeek
