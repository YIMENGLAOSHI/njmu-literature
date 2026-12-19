# 血清 IL-6 与血管内治疗后功能结局：梗死体积增长的中介作用（*Frontiers in Immunology*，2026）
证据基础：全文（*Frontiers in Immunology*，2026;17:1800891；DOI: 10.3389/fimmu.2026.1800891）

## 第三遍：写作、报告规范与可复现性

### 队列起始时间自相矛盾

方法写"EVTRNA trial was a cohort study starting in March 2020"，结果写"Of 200 patients enrolled in the EVTRNA trial between September 2020 and June 2022"。同一队列的起始时间在同一篇文章里出现两个版本，相差半年。对于一项以登记号（NCT04230785）为背书的研究，入组窗口是最基本的事实，出现这种矛盾会让读者怀疑数据整理与核对流程。

### 表格脚注出现明显的字符串损坏

Table 1 脚注写"FIV, ﬁnal infarct volumssadfe"——"volumssadfe"显然不是任何英文单词，是排版或生成过程中的乱码残留。同一张表还有"Cerebral hemorrhage 2 (3.70) 1 (1.96)"等小样本单元格，报告本身可以接受，但脚注乱码说明校对付诸阙如。Graphic abstract 中把 LVO 写成"LOV"，也是同类问题。对一篇讨论机制的论文，这类错误会直接损害读者对数据可靠性的信任。

### 排除流程的文字描述与预设标准不一致

方法列出六条排除标准（感染史、抗生素/精神药物/免疫抑制治疗或放化疗史、<18 岁、恶性肿瘤/自身免疫病/重要脏器功能障碍、7 天内死亡），结果却只用一句话概括为"posterior circulation infarction, without MRI evaluation before EVT, incomplete follow-up data, infection before admission and history of malignant tumors"。方法中的"7 天内死亡""重要脏器功能障碍""免疫抑制治疗"等标准在结果中没有对应的排除人数；而结果中出现的"后循环梗死""缺少术前 MRI"在方法里又没有写入排除标准。两处清单不能互相映射，读者无法复原 200→105 的筛选过程。

### 中介分析的统计细节缺失

全文只写"Mediation analysis was performed"，没有说明使用的模型（线性/ logistic 中介）、是否采用 bootstrap、重抽样次数、中介效应比例的置信区间，也没有给出直接效应与间接效应的点估计与区间。Figure 6 只呈现路径系数，读者无法判断 21.37% 的精度。使用 SPSS 32 完成中介分析而不注明具体过程（如 PROCESS 宏及其模型编号），在方法学上不可复现。

### 语言与术语

局限性段落出现"Forth"（应为 Fourth）；正文多处"was associated with a unfavorable""remained an independently associated"等冠词与搭配错误；"the three core mediation assumptions were verified and satisfied"这类断言式表述在英文写作中显得过度自信。整体语言未达到发表级润色，且部分句子（如"strict temporal causality … exclude reverse causality"）在逻辑上把"时间顺序"等同于"排除反向因果"，属于概念误用。

### 报告规范与可复现性

未提供 STROBE 清单；未报告缺失数据比例与处理；未报告 IL-6 检测的批内/批间变异与检测下限；未公开数据与分析代码（数据声明为常规的"available upon request"）。对一项以中介分析为核心卖点的研究，缺少上述任何一项都会使独立复核无法进行。

### 无法核实（需补充材料）

入组起始时间的正确版本；方法与结果两份排除清单的对应关系；90 天内死亡者的处理；中介分析的模型与 bootstrap 设置；IL-6 检测的方法学参数；STROBE 清单；数据与代码——本批判依据可见 PDF 无法核实。

DeepSeek
