# 苏格兰全年龄组呼吸道合胞病毒与人偏肺病毒住院负担比较：一项回顾性分析（*Infectious Diseases and Therapy*，2026）
证据基础：全文（*Infectious Diseases and Therapy*，2026;15:2477–2489；DOI: 10.1007/s40121-026-01402-8）

## 第一遍：研究方法与统计

### 主图用的是外推计数，实测数据被放进补充材料

图 1（正文唯一的 IRR 图）的图注写明"Extrapolated incidence rate ratios"，即以洛锡安（Lothian）按年龄与月份分层的阳性率，外推到其他 health board 的 RTI 住院数后得到的估计；基于实验室实测计数的同一分析放在补充材料 S9，洛锡安单地区的分析放在 S11。等于把模型生成的数据作为主结果、把观测数据作为敏感性分析。对一项以"全国常规数据"为卖点的研究，这样的层级安排需要明确论证：为什么外推优于实测，以及在何种假设下外推可信。

### 只有阳性结果、没有检测总数，IRR 的分子分母都无法校正

方法明确写"Only positive test results were available; data on negative tests or the total number of tests performed were not available"，且"testing practices in other health boards were unclear"。RSV 与 hMPV 的计数各自受"是否送检"支配，而两个病毒的送检倾向在本研究中恰恰不同（作者在讨论中承认 RSV 可能比 hMPV 检测得更一致）。IRR 因此是"检出比"而非"发病比"。缺少检测分母，意味着无法用 test-negative 设计、也无法做阳性率校正，只能依赖洛锡安外推这一条路径，而该路径又建立在"各 board 阳性率相同"的强假设上。

### 零计数层被整层剔除，剔除方向与偏倚方向一致

方法写"Strata with zero laboratory-confirmed RSV or hMPV RTI hospital admissions were excluded, as IRRs could not be estimated in such cases"。零计数恰好出现在比值最极端的层：2020/21 季 18–49 岁与 50–59 岁无 RSV 病例，IRR 无法估计；而若某层 hMPV 为零、RSV 不为零，该层本应对 RSV/hMPV 比值贡献极大值，剔除后比值被拉向 1。作者未说明剔除的层数、年龄组分布与对合并估计的影响，也未做零膨胀或惩罚式（Firth）回归等替代处理。

### 分析单位是住院 episode 而非患者，重复入院被重复计数

结果段称"13,807 unique laboratory-confirmed RSV-associated RTI … hospital episodes"，统计段写"All analyses were conducted at hospital admission (episode) level"。28 天洗脱只作用于实验室检测（多次阳性合并为一次），并未合并同一患者的多次住院；一个儿童在同一季内两次因 RSV 入院会计为两集。Poisson 回归要求计数相互独立，按患者聚类的数据应用稳健方差或随机效应，本文两者都没有，95% CI 因此可能偏窄。

### 严重度指标明确不做检验，摘要却给出"相当"的判断

方法写"formal statistical comparisons between viruses were not performed for severity outcomes to avoid potentially misleading results"，理由是若干组事件数少于 5、各 board 检测政策不一。这一自我约束是恰当的。但摘要写"with broadly comparable outcomes between the two viruses"、结论写"hMPV demonstrated comparable disease severity"，都是在没有检验、且点估计方向并不一致的情况下作出的等效判断。"未检验"与"相当"之间不能划等号。

### 年龄分层不连续，0–5 月龄的分母也未说明

表 1 的年龄组为 0–5 个月、6 个月–1 年、2–4 岁、5–17 岁、18–49 岁、50–59 岁、60–74 岁、≥75 岁："6 个月–1 年"与"2–4 岁"之间，12–23 月龄这一段没有归属；若"6 个月–1 年"实为 6–11 月龄，则应写作"6–11 months"。此外，0–5 月龄的发病率分母需要按月龄的活产数，方法只写"mid-year population estimates corresponding to the end of that season"，未说明婴儿子组的分母如何构造，也未说明 2021 年人口普查后重新基准化（文献 17 提到 rebased estimates）对 2017–2020 各季发病率的影响。

### 严重度的置信区间用 bootstrap，但未给重抽样单位与次数

方法写 ICU 率与 CFR 的 95% CI"derived using nonparametric bootstrap resampling"，未说明重抽样单位是患者、住院 episode 还是年龄组内的行，也未给重抽样次数与所用分位数法。对含零事件的组（hMPV CFR 下限为 0%），百分位 bootstrap 会给出退化的区间，需要偏差校正或精确法；文中 0%–3.19% 这一区间因此难以判断其覆盖率。

### 无法核实（需补充材料）

- 各 health board 的 RTI 住院数与送检率，用于评估外推的敏感性；
- 被剔除的零计数层数量与年龄分布；
- 同一患者多次入院的分布与聚类校正；
- 0–5 月龄与 6–11 月龄的发病率分母构造方式；
- bootstrap 的重抽样单位、次数与区间方法；
- 民族缺失 6%（851 例）的处理方式；
- 数据连接的成功率与未匹配比例；
- 2020/21 季 18–59 岁"零 RSV"是否与检测策略有关。

DeepSeek
