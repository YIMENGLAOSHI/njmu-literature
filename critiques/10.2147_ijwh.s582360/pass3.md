# 女性盆腔炎性疾病的全球与区域负担（1990–2021）及至 2046 年的预测：2021 年全球疾病负担研究结果｜International Journal of Women's Health，2026

证据基础：全文

## 第三遍：写作、报告规范与可复现性

### 一、摘要首句与被报告的估计直接冲突

Abstract-Results 首句："From 1990 to 2021, an increase in the age-standardized prevalence rate (ASPR) (EAPC=−0.02, 95% confidence interval (CI): −0.07 to 0.02) was observed in PID." 用 "an increase" 引导一个点估计为负、区间跨零的 EAPC，语法与数据相悖；紧接一句又自陈 "Although our findings show an EAPC of −0.02 and stable incidence rates (ASR), the global burden continues to grow"。同一段内先断言上升、再承认稳定、最后仍称增长。摘要是被引用最多的部分，这类句子会被原样转引。

### 二、Methods 节装的是引言内容

"Methods—Data Sources and Extraction" 开头连写三段关于美国住院患者样本数据库的回顾性队列、基于 TECH-N 临床试验的 Markov 模型、巴基斯坦多中心观察研究的内容，并以 "Therefore, addressing PID issues urgently requires a dual approach" 收束。这些是研究空白的论证，属引言；置于方法节既破坏 IMRaD，也让读者误以为本研究使用了上述数据。方法节真正需要的 GBD 2021 建模流程（DisMod-MR 版本、crosswalk 与数据纳入标准）与 PID 特异数据源清单，反而一句未提。

### 三、参考文献 DOI 至少三处错配

Ref 31（Zheng Y, Lancet Infect Dis 2022）标注 DOI 10.1016/S0140-6736(24)00933-4，该 DOI 属 GBD 2021 风险因素论文（Ref 17）；Ref 32（Zhang J, Lancet Child Adolesc Health 2022）标注 10.1038/s41591-022-01990-1，属 Murray 的 Nat Med 述评（Ref 21）；Ref 34（Luu LDW, Microb Genom 2025）标注 10.1097/01.AOG.0000175193.37531.6e，为妇产科另一刊物的 DOI 形式。同一文献号 34 在 Discussion 中还被同时用于"COVID-19 为全球 DALY 首位原因"与"阴道微生态病例对照研究"两处互不相关的陈述。按 DOI 回溯会落到完全不同的论文。

### 四、图、软件与数据

Figure 4 图注写 "predicted results ... by sex globally"，而研究人群为女性、正文无性别分层，图注疑为模板残留；Figure 5 仅有标题 "Schematic summarizing drivers of PID burden"，正文未对其内容作任何说明，读者无法核对示意图中的每条驱动因素来自哪一节。统计软件只写 "R software (version 4.0.2)"，未给 EAPC 回归、层次聚类、BAPC 所用包与版本（nordpred、BAPC、INLA 等），而 BAPC 对先验与年龄-时期设定敏感，缺包版本即不可复现。Data Sharing 仅给 vizhub 网址，未给具体的筛选条件、提取日期与下载脚本。

### 五、术语与叙述规范

ASPR 与 ASR、prevalence 与 incidence、STI 与 STD 在摘要、结果、讨论间交替出现而无统一约定；Table 1 把国家与区域、SDI 分层混排于同一张表（"Globally/Age/SDI region/GBD region" 分段），正文却在同一句内并列国家值与区域值，读者易误作同层级比较。Discussion 写 "a case-control study34 published in Microbial Genomics in December 2025" 与 "A meta-analysis36 published in November 2025"，把发表时间嵌入正文属新闻式表述，宜改为引文标注；"This implies that adhering to past empirical treatment regimens significantly increases the risk of treatment failure" 一句由一项耐药率调查报告直接推出治疗失败风险，属跨证据类型的推断。

### 六、伦理与贡献声明的适用性

伦理节说明使用公开匿名汇总数据、依中国《涉及人的生命科学和医学研究伦理审查办法》申请豁免，这一处理与数据类型相符，值得肯定。不足在作者贡献段为通用模板句，未按 CRediT 区分谁完成了数据提取、谁执行 EAPC 与 BAPC 建模、谁作图；对一篇以二次数据分析为主的文章，"数据提取与建模"恰是最需要署名的环节。Funding 列三项基金，但未说明各基金与本研究的具体关系。全文亦未声明遵循 STROBE 或 GBD 官方分析报告建议，读者无从判断报告完整性的自查依据。

DeepSeek
