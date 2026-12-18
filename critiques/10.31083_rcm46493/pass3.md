# A Novel ApoB/ApoA1 Ratio-Integrated Nomogram to Predict Cardiogenic Shock After Acute Myocardial Infarction（整合 ApoB/ApoA1 比值的新列线图预测急性心肌梗死后心源性休克）｜Reviews in Cardiovascular Medicine，2026
证据基础：全文

## 第三遍：写作、报告规范与可复现性

### 一、TRIPOD 的关键缺项

按 TRIPOD 逐条对照：研究对象与结局定义交代清楚（2.1 节），预测因子定义与测量时点写明（入院即刻空腹静脉血），但缺三类核心内容——其一，模型完整方程（截距＋各系数），正文只给 OR 与列线图，读者无法从列线图反推概率；其二，缺失数据的处理方式，仅以"缺少关键数据"作为排除标准，未报各变量缺失比例；其三，模型性能的报告维度，校准只有曲线图，未给校准截距与斜率，也没有 optimism 校正。此外未声明本研究遵循 TRIPOD，属"部分符合"。

### 二、摘要与正文信息不对称

摘要 Methods 只有两句：一句说回顾性队列，一句说纳入时间窗（2022-12 至 2025-07），既无样本量（2164），也无事件数（105）、无单中心、无结局操作性定义、无验证方式；Results 给 AUC 与校准/决策曲线的定性结论，却不给事件数。只看摘要的读者无法判断这是一项多大的研究、事件率多低——而事件率恰是解读 AUC 与 DCA 的前提。

### 三、图表与正文的错位

Fig. 2 图注列出 6 个缩写（WBC、RR、D-dimer、SBP、ApoB/ApoA1、HR），未含白蛋白与血糖；Fig. 4 列线图图注只列 5 个变量（HR、RR、SBP、WBC、ApoB/ApoA1），而最终模型为 8 个变量。图注未覆盖模型的全部预测因子，读者对着图数不出 8 项。Table 1 中训练集中性粒细胞 7.7±3.3、测试集 8.0±3.9，正文写成 "significantly higher neutrophil count in the test cohort (7.7±3.3 vs 8.0±3.9)"，数值顺序与"测试集更高"的表述相反，虽可由语序解释，但极易误读。

### 四、可复现性

数据声明为 "available from the corresponding author upon reasonable request"，这不构成可复现方案。要让他人复现，至少需：7:3 拆分的随机种子或拆分清单、完整的模型系数与截距、校准曲线与 DCA 的原始数值、LASSO 的 λ 选择与交叉验证折数。软件一项写 "MSTATA (www.mstata.com)"，该名称无法核实是否为常用统计环境，若为自建工具应说明版本与关键函数。

### 五、伦理与声明的内部矛盾

研究为回顾性病历资料分析，伦理节却写 "All participants in the study provided written informed consent"，与"仅查阅电子病历"的设计不协调，应明确是豁免知情还是回顾性知情同意。批件号 KY20250722-07 的编号日期接近 2025 年 7 月，而数据收集截止亦为 2025 年 7 月，宜说明属备案性质。资助"无"、利益冲突"无"、数据声明有，三项齐备，值得肯定。

### 六、写作层面的重复

Discussion 用近一半篇幅铺陈 ApoB/ApoA1 在其它心血管疾病中的预后证据（缺血性卒中、心梗、心血管死亡、AMORIS 队列等，文献 27–34），却只用两句谈本文队列的实际情况；"three significant advancements"一段与前文的文献铺陈重复。建议压缩外部证据、把篇幅让给校准、决策曲线与队列特征。

DeepSeek
