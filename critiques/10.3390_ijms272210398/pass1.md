# 抑郁症死后脑组织中星形胶质细胞谷氨酸与钾相关 RNA 的表达（*International Journal of Molecular Sciences*，2026）
证据基础：全文（*International Journal of Molecular Sciences*，2026;27:10398；DOI: 10.3390/ijms272210398）

## 第一遍：研究方法与统计

### 62 例的名义样本，有效信息远少于 62

主分析为 30 例抑郁、32 例对照，模型含诊断、处理批次与 BGI 平台指示共 13 个参数，作者称设计满秩。但文中明确"Sex, chemistry and HiSeq use were nested within the processing batch"，即批次已吸收性别与测序化学；同时"the two BGI libraries in the primary sample were both cases"——若某批次内只有病例，该层对诊断系数不提供任何层内信息，只贡献方差。再加上女性病例全部来自 Douglas、18 名女性对照中 10 名来自 Miami，女性部分的诊断对比实际由 8 名 Douglas 对照支撑。62 这个数字掩盖了识别诊断效应所依赖的有效例数。

### 稀疏基因的检出率差异直接生成"表达差异"

KCNJ10 在病例的星形胶质细胞核中位检出率为 14.9%，对照为 21.4%；SLC1A2 为 92.5% 对 96.3%。在一个只有约六分之一细胞核检出的基因上做 pseudobulk log2 CPM（prior.count=2），组间检出率相差四成会机械地压低病例组的标准化计数，而 TMM 归一化与先验计数都无法消除这一机制。文中把测序深度类协变量（每核中位 UMI、检出基因数）只放进扩展模型（4.4 节），主模型里没有；500 次固定 20 核重抽样的中位数（−0.688、−0.559）也只是在同样深度结构内变动，不能回答深度差异本身。

### 把中介变量当协变量调，得到的不是"更真的"效应

星形胶质细胞核比例在两组间为 3.95% 对 11.52%（log-odds 差 −1.145，95% CI −1.676 至 −0.615），这一差异的量级远大于表达差异。既然诊断强烈影响该比例，它就是中介而非混杂；把中介放进回归得到的 −0.269（−0.643 至 0.105）与 −0.407（−0.903 至 0.089）是"控制中介后的直接效应"，其可解释性依赖暴露—中介无交互、中介—结局无未测混杂等假设，而诊断×比例交互的区间（0.072，−0.470 至 0.614；−0.165，−0.809 至 0.478）宽到无法支持这些假设。作者反复声明"do not identify a uniquely correct biological estimate"，这一自我限定是对的，但摘要把 −0.27 与 −0.41 并列呈现，读者仍会把它当作校正后的真值。

### 多重性只在族内处理，族外不处理

文中把检验分成多个 BH 族：六个参照标志物的两两对比、八个情境面板、四项亚型×程序、四项条件相关、18 项细胞组成对比、12 项检出/丰度对比，各自校正。问题有三：其一，方法写"Six investigator-defined panels were recorded"，结果与方法后文却出现"eight contextual panels"与"Five met the requirement"，同一校正族到底是 5、6 还是 8 个检验，三处不一致；其二，钾程序自身的 q=0.00276 是在"八个情境面板"内校正得来，把目标面板放进自己的校正族会人为放宽阈值；其三，作者承认"Correction within separate test families does not account for the overall multiplicity of the research process"——即在搜索性再分析中，族数本身是事后划定的。

### 主终点未经预注册，且被声明为"本地记录"

4.1 节写"The glutamate index was the single primary astrocyte endpoint, recorded locally rather than publicly preregistered"，钾程序、参照集、条件相关、核比例比较均为探索性。在没有公开时间戳分析计划的情况下，"先记录后检验"依赖作者自述，而外部参照的两版定义（初版与剔除转运体/受体/泵家族的限制版）是"addresses identified overlap"之后才设定的——这是典型的事后分叉路径，两版结果相差（−0.359 与 −0.335）虽小，但选择过程本身不可复核。

### 统计推断工具混用

诊断系数用 HC3 稳健协方差与残差 t 区间，基因水平用 edgeR 准似然；但条件相关改用常规 Pearson/Fisher，自由度按 n−rank(X)−1 计（48/47/47/46），作者自己指出"these conventional Pearson/Fisher inferences assume independent donors and an approximately bivariate-normal conditional distribution; unlike the diagnosis effect intervals, they do not use an HC3 covariance estimate"。在 10,000 次匹配抽样已经显示相关分布高度依赖基因选择的情况下，仍以 Fisher 区间作主推断，口径不统一。组织队列中 GSE92538 用的是"deposited batch-adjusted donor mean expression matrix"，在其上再校正年龄、性别、pH、PMI，属对已校正数据的二次校正，且 pH 取自小脑而非 DLPFC。

### 无法核实（需补充材料）

"八个情境面板"与"六个预设面板"的对应关系及各面板基因清单；BGI 两个文库是否构成纯病例层及其对诊断系数的影响；每例贡献的星形胶质细胞核数分布（20 核阈值下的实际深度）；主模型未纳入深度协变量的理由；外部参照两版定义的确定时点；GSE92538 已批次校正矩阵的原始校正模型；条件相关的 HC3 版本敏感性结果。

DeepSeek
