# 基层糖尿病患者的健康相关生命质量存在亲富不平等：一项横断面研究（*Patient Preference and Adherence*，2026）

证据基础：全文（*Patient Preference and Adherence*，2026;20:625768；DOI: 10.2147/PPA.S625768）

## 第三遍：写作、报告规范与可复现性

### STROBE 声明了，但几条关键条目落在摘要之外

方法开篇写 "The manuscript follows the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) guidelines for cross-sectional studies"（L142–144），随后设计、场所、时间、纳排标准、变量定义、统计方法逐条对应，结构上确实按 STROBE 走。缺的是摘要层：STROBE 摘要条目要求给出抽样方式与应答率，而摘要只写 "433 adults with diabetes were recruited"，既未提应答率，也未提从 556 到 433 的两次剔除。随文是否提交 STROBE checklist 也未说明。

### 摘要的样本口径与正文不一致

摘要："In July 2025, 433 adults with diabetes were recruited from two community health centers in Harbin using random sampling from electronic health records"（L41–42）。正文：556 人完成问卷，512 份有效，433 例进入分析（L156–159）。"recruited" 用 433 是口径滑移——被招募的是 556 人，433 是分析样本。这类滑移会让读者低估选择性损耗，也掩盖了完全案例删除 79 人这一事实。

### 表格体例：Q1–Q5 与"固定区间"自相矛盾

方法明确写收入是"categorized into five fixed income brackets"（L186–187），不是按样本分布切出的五分位；但 Table 1 的分组标签是 "Q 1 (≤20,000) … Q 5 (>80,000)"。Q 通常指 quintile，与固定区间混用会让读者误以为各组人数相等（实际为 79/111/90/75/78）。Table 1 跨页续排时表头重复且分类变量（教育、保险）的百分比与总数偶有错位，需以原表核对。百分比普遍保留两位小数（49.19%、92.38%），在 n=433 下过度精确，一位小数已足够。

### 伦理审批的辖区需要一句说明

伦理声明写 "approved by the ethics committee of Nanjing Medical University (2024-871)"（L2039–2040），而数据采集在哈尔滨两家社区卫生服务中心完成，第一作者单位是哈尔滨医科大学。跨机构、跨省采集的现场研究，通常需现场机构或属地伦理委员会的审批或备案。这不必然是问题（合作研究可由主责单位统一审批），但正文未作任何说明，读者无从判断；建议补一句"经哈尔滨医科大学及两家社区卫生服务中心伦理备案"。

### 可复现性：数据与代码均不开放

Data Sharing Statement 为 "not publicly available but can be requested from the corresponding author upon reasonable request"（L2034–2036）。对一项以 EQ-5D-5L 效用值、收入分档与分解权重为核心的研究，第三方至少需要：价值集版本（文中引 Chinese value set，但未给映射算法）、排序变量构造方式、bootstrap 种子、Tobit 设定。软件版本已报（Stata 17.0、R 4.6.1，L277），这是加分项，但不足以支撑复算。

### 写作层面的两处小瑕

一是"cold region"作为卖点在引言与讨论中反复出现，作者又两次声明不检验气候的因果作用（L110–112、L1953–1960），自我约束清楚，但这一设定在摘要中仍占一句，与其证据分量不匹配。二是摘要与正文对同一发现的措辞强度不同（摘要 "may have an equalizing effect" vs 正文 "cannot be taken as evidence of a causal equalizing effect"），宜统一。

### 无法核实（需补充材料）

Table 4 的完整分解列（弹性、集中度、贡献率、残差项）、Fig. S1/S2 的集中曲线、Tobit 模型的系数与边际效应、离群值判定规则、Table 2 中被省略的组别、STROBE checklist 是否随文提交，均无法核实。

DeepSeek
