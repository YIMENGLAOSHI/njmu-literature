# 急诊平扫 CT 风险影像评分预测脑肿瘤神经病理分级：一项经病理验证的研究（Emergency Non-Contrast CT-Based Risk Imaging Score for Predicting the Neuropathological Grade of Brain Tumours: A Pathology-Validated Study）

*Journal of Multidisciplinary Healthcare*，2026 年（19:639261）

证据基础：全文

## 入组流程与样本量：只有终点数字

方法"Study Design and Participants"节按纳入、排除标准逐条列出后，仅以"After screening, 126 patients were ultimately enrolled"作结，全文没有筛查人数、逐级排除人数与排除原因分布，也没有流程图；这与文中声称遵循 STARD 2015 的要求直接冲突。研究未做样本量估算或效能分析。最终 57 例低级别、69 例高级别，4 个进入多因素模型的征象对应约 17 EPV，表面上达标，但表 4 中四个 OR 的 95%CI 上限分别达到 30.62、19.76、31.75 与 35.22，这种宽度是稀疏数据或准分离的典型表现，作者未采用 Firth 惩罚或精确 logistic 回归。

## 评分构建：预设权重，未做计分学评价

ERIS 由 8 个预先设定的征象相加，0–14 分，权重按"severity-based scheme"由作者给定而非来自回归系数（方法"Construction of ERIS"节第 1 段明言）。作为一份拟供床旁使用的评分，文中未报告任何计分学指标：无条目间相关、无内部一致性、无总分分布图，也未检验 0／1／2 三档是否等距。方法同时声明 ERIS 与随后的四变量 logistic 模型是两个不同产物，但二者在结果中交替出现，读者难以判断哪个是"主模型"。

## 一致性评价：只给区间，且用共识值建模

ICC 0.81–0.94、κ 0.79–0.91 只给区间，未给 8 个征象的逐项数值（结果"Inter-observer agreement"段）。更关键的是，两读者分歧时由第三位上级医师盲法裁决，"the final concordant value entered the analysis"（方法"Head NCCT Acquisition"节末段）。这意味着进入模型的是经过三人协商的最优读数，而真实场景是单读者即时判读；以共识值估计的性能必然优于临床可用性能，作者未讨论这一乐观偏倚。

## 核心数值自相矛盾

结果"Independent Predictors"之后一段称 ERIS 的 ROC 分析"AUC 为 0.92（95%CI 0.87–0.97）"；紧接着"To assess internal validity"段又称"apparent AUC was 0.96, estimated optimism 0.02, yielding an optimism-corrected AUC of 0.94"。同一评分在同一队列出现两个表观 AUC（0.92 与 0.96），且校正后 0.94 高于其中一个表观值——按 optimism correction 的定义，校正值只能小于或等于表观值，此处方向相反。讨论首段又写"an AUC of 0.92 that held at a robust 0.94 after bootstrap internal validation"，把内部校正描述为性能提升。这是全文最严重的统计报告错误，也使 0.92、0.94、0.96 三个数字全部失去可信来源。

## 切点与校准

最佳切点由 Youden 指数在同一批 126 例中选出（≥8），未做切点的乐观度校正、未分割样本验证，也未报告该点的似然比与后验概率。校准仅以图 5B 一条曲线呈现，无斜率、无截距；且 ERIS 是整数评分而非概率模型，"校准"的对象究竟是 ERIS 还是四变量模型，正文未交代。四变量 nomogram（图 4B）被作为床旁工具给出，但全文没有它的 AUC、CI、校准或任何验证结果。

## 多重比较与二分类化

方法"Statistical Analysis"节自陈未做多重比较校正，8 个征象、3 个标志物与 Ki-67 相关分析均报告名义 P 值，这一点披露是诚实的。但表 3 把 Table 1 中的 0/1/2 分级征象压成"有／无"（如瘤周水肿 22.8% vs 75.4%），描述口径与评分口径不一致，读者无法据表 3 复原 ERIS 的实际计分分布。

DeepSeek
