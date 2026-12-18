# 代谢组学刻画腺苷在卵母细胞质量与胚胎发育中的作用（Cell Death & Disease，2026）
证据基础：全文

## 一、数字与措辞在两处对不上

正文写"148 metabolites were measured"，Fig. 1C 图注写"the distribution of 112 metabolites"；正文称 26 个代谢物在 logistic 回归中显著、15 个经线性回归确认，Table 2 标题却只写"consistent results in different regression models"，未说明被剔除的 11 个按何规则剔除。这类漂移直接影响读者对筛选强度的判断。另一处是摘要的"CX37 gap junction protein"与实验的 mRNA 检测不对应。

## 二、统计描述与图注冲突，显著性呈现不统一

Methods 写 Dunnett，Fig. 2、Fig. 4、Fig. 5 图注写 LSD；正文多数比较只用星号（*、**、***）标注，仅少数图给 P 值（Fig. 1G 的 0.0267、Fig. 4N 的 0.0334），且未说明对应哪种检验、是否校正。代谢组数据通常偏态，却以 mean ± s.e.m. 报告、以箱线图呈现，两种表达混用而无说明；箱线图仅说明四分位与极值，未交代点是否叠加。

## 三、注册与伦理的时序问题

伦理段写"registered in the Chinese Clinical Trial Registry under ChiCTR1800018547"，而样本采集时间为 2015 年 11 月至 2017 年 2 月。注册号年份为 2018，晚于采样，属回顾性注册，摘要与正文均未声明；伦理批准只写"reviewed and approved"而无批件号，末句"All activities involved in this study were fully ethical"是修辞而非信息。

## 四、可复现性：给足了什么，缺了什么

做得好的部分：Smart-seq2 原始数据存于 SRA（PRJNA1127060）、代谢组以 Source Data 提供、引物序列在 Supplementary Table 4、成像与抗体稀释度齐备、卵泡计数采用盲法、统计人员对分组设盲、随机分组与样本量有交代。缺的是：LC-MS 原始谱图未存公共库（仅峰表），无内标、无 QC 样本、无批间 CV、无缺失值填补说明；代谢物鉴定仅"精确质量+保留时间与商品标准品比对"，未给二级谱匹配分值；无分析代码；"other unprocessed data upon reasonable request"覆盖了原始图像等关键项。

## 五、图表与图注的信息量不均衡

比例尺、抗体稀释度、染色方法、检验名称在图注中基本齐备，这是优点；但"representative images"类图（Fig. 3C、Fig. 4J、Fig. 7H）只给代表性视野，未给每组样本量与重复次数，读者无法判断所选视野是否典型。Fig. 1C 的热图把 112 个代谢物压缩在五条通路里，色标与聚类方式未说明；Fig. 7B 的 Venn 图给出 10,936 个共有基因，但未交代三组各自的检出基因数与过滤阈值。补充材料承担了关键证据（Supplementary Fig. 3 的 GO/KEGG、Supplementary Table 2–3 的差异基因表），正文却未在相应结果处注明筛选标准，读者须自行拼接。

## 六、写作层面的三处归因过度

讨论称"our findings support JNK, CycB1, and Cdc27 as causal downstream"，而所用工具（anisomycin、Ro-3306、proTAME）均有多靶点，措辞宜降为"consistent with"。摘要"we identify adenosine disequilibrium as a metabolic fingerprint"，identify 用于一组相关性观测，宜改为 propose。此外 Fig. 8 的机制图把未实测的 cAMP/PKA 与 MPF 画成实线环节，图形语言比文字更容易被读者当作结论。

DeepSeek
