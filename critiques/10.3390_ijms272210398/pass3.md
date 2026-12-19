# 抑郁症死后脑组织中星形胶质细胞谷氨酸与钾相关 RNA 的表达（*International Journal of Molecular Sciences*，2026）
证据基础：全文（*International Journal of Molecular Sciences*，2026;27:10398；DOI: 10.3390/ijms272210398）

## 第三遍：写作、报告规范与可复现性

### 正文里残留着审稿阶段的用语

3.5 节写"The primary glutamate endpoint was specified locally…potassium, reference, covariance and reviewer-requested analyses were exploratory"。在一篇已发表论文的方法与讨论中直接出现"reviewer-requested analyses"，等于把与审稿人的往返过程写进了最终稿。这一表述虽然有透明性上的价值，但不符合期刊对终稿的要求：应改为"post hoc exploratory analyses"并附分析时间线，而不是把内部评审流程当作方法学标签。

### 同一批检验的族数在三处不一致

4.1 节："Six investigator-defined panels were recorded before estimating initial tissue effects…Five met the requirement of at least two genes and 50% common coverage"。4.3 节："Eight contextual panels formed a separate correction family"。2.2 节结果："q = 0.00276 across eight contextual panels"。6 个预设、5 个可用、8 个参与校正，三个数字无法同时为真。校正族的大小直接决定 q 值，这一处不一致使钾程序的核心显著性无法复核。

### 图注承担了本应写在方法里的推断细节

图 3 的图注里给出了经验上尾比例的计算式"(exceedances + 1)/(draws + 1)"、4592 与 6164 两个计数、以及"it is an empirical comparison, not a significance test"的限定；图 4 的图注说明十二个估计"are covariate adjustments of the same 62 donors, not independent validation analyses"。这些是方法学论证，放进图注而非方法节，会让只读正文的读者错过最关键的自我限定。同理，图 5 图注中 30 与 29 的有效例数（剔除技术性单一层后）也只出现在图注。

### 术语在四个词之间漂移

"program""index""panel""contrast"在全文交替使用：有时指固定的三个基因（program），有时指三个 log2 CPM 的算术均值（index），有时指用于校正族的六个面板（panel），有时指目标减参照的差值（contrast）。同一段内"the two programs"与"the two indices"混用。核比例也有三种说法："astrocyte nuclear representation""astrocyte logit fraction""nuclear composition"，而分母在不同分析中分别是全部保留核（71 例）与胶质细胞核（敏感性分析），读者需要自行拼接。

### 数值报告本身相当规范

需要指出，本文的数值报告质量高于同类再分析：摘要的 −0.83（−1.28 至 −0.37）与正文 −0.827（−1.282 至 −0.372）一致；r=0.48（0.23–0.67）与 0.480（0.227–0.672）一致；组织合并 −0.42（−0.89 至 0.04）与 −0.424（−0.889 至 0.041）一致；每张图都声明配有 source data 表；置信区间一律点wise并明示未按多重性加宽。可复现性的短板不在数字，而在流程与代码。

### 代码与 AI 参与分析的披露不足

Data Availability 写分析代码与处理后的供体级数据"are provided in the supplementary code and processed data for public release with the article upon publication"，没有仓库地址、版本号或 DOI；软件只给出 edgeR 4.10.5，未给 R 版本、DESeq2 与 TMM 相关包版本、随机种子（仅正文提到 seed 20261027 用于匹配抽样）。4.8 节披露"MindCode Scientific Agent assisted with coding, data preprocessing, data analysis and visualization"，致谢又列出 OpenAI Codex 与 Claude Code 分别协助稿件与图形实现，并给出商业站点 mindcode.cc。分析环节由商业 AI 代理执行而仅以"作者审阅并负责"一句带过，缺少逐步骤的人工核验说明，这在以再分析为核心卖点的论文里是可复现性的实质风险。

### 伦理与数据使用

作为对公开去标识数据的二次分析，作者的伦理表述（原始采集由源研究负责、本研究无新招募、无个人接触）符合常规，且未虚构审批。缺口在于未说明各源队列的数据使用条款（尤其含死后人脑与临床诊断信息的 GSE213982）以及是否取得数据保管方许可。文末还有两处排版错误："M24_2.Clinical labels"缺空格、"filterByExpr (version 4.10.5)using"缺空格，出现在方法核心句上。

### 无法核实（需补充材料）

代码仓库与版本；R 与各包版本；校正族的最终定义（6/5/8）；AI 代理生成代码的人工复核记录；各源队列的数据使用许可；补充表 S2、S10、S17 的实际内容与本文数字的对应关系。

DeepSeek
