# 新辅助 PD-1 阻断增加原位肺癌模型对机械通气肺损伤的易感性｜Frontiers in Physiology，2026
证据基础：全文

## 一、ARRIVE 2.0 关键项缺口

伦理批号（IACUC-2406123）、品系、周龄、体重、SPF 条件、麻醉与安乐死流程写得完整，值得肯定。缺的是：样本量依据（作者自认无先验计算）、随机化具体方法、分配隐藏、病理以外的盲法、排除例数的逐只说明（两个通气组各 2 只死亡，无死因与时点）、humane endpoint 定义，以及是否报告了全部预设终点。ARRIVE 清单未作为补充材料提供。

## 二、两处单位错误直接影响可复现

方法 Orthotopic lung tumor model 段写"5 × 10^5 of cells in 10 mL of a 1:1 DMEM/Matrigel mixture"，10 mL 悬液无法经肋间隙注入小鼠右肺，应为 µL；Histopathological Analysis 段"sectioned at a thickness of 4 mm"，石蜡切片 4 mm 不可行，应为 µm；同类还有 proteinase K"20 mg/mL"。这些不是文风问题，而是他人照做即失败的操作参数，须以勘误更正。

## 三、离散度指标前后不一致

Statistical analysis 段与图 2 图注写 mean ± SD，图 1 图注写 mean ± SEM，同一篇文章两种口径且未说明各自用于何处。以 n=5 计，SEM 约为 SD 的 0.45 倍，读者据图判断的离散程度会差近一倍。

## 四、关键证据被移入补充材料

效应量（S1）、均值差与 95% CI（S2）、ANOVA 假设诊断（S3）都在补充材料，正文只留 P 值。本文样本量小、区间宽，正是最应把区间放进主文的场合；建议至少在主表给出各组均值、SD 与关键对比的 CI。

## 五、摘要层全是定性词

期刊摘要未附任何数值：无各组均值、无交互 P、无 CI，仅以"marked reduction""more pronounced""substantially higher"描述差异。本文的效应量本已偏小（Con+MV 与 Con 的损伤评分仅 P=0.0301），缺少数字会让摘要在二次引用中被读成更大的效应。

## 六、时间线与方法可互相核对的部分

图 1A 标注给药日为 Day 14、16、18、20，与方法"Commencing 14 days post-implantation"及"final anti-PD-1 dose on Day 20"一致；通气 Day 28、取材 Day 29 亦自洽；随机分为五组的表述与图 2 的个体散点（每组五个点）对得上。这一层没有发现矛盾，说明实验记录本身是整齐的。

## 七、数据与代码可得性

Data availability 写"will be made available by the authors, without undue reservation"，属最弱一档承诺：无仓库、无登录号、无数据文件清单。呼吸力学原始波形、IVIS 光子通量、CT 序列、切片全扫描图与 ImageJ 宏均未公开；TUNEL 定量依赖固定阈值脚本，不公开即不可复核。考虑到本文同时用了 GraphPad Prism 10 与 R 两套软件，至少应公开 R 的建模脚本与阈值宏。

## 八、引用与文风

引言以 Nat Rev Clin Oncol 的 news & views（Cascone 2025）与 NEJM 通讯（Horita 2024）支撑"新辅助免疫治疗改善长期生存"，宜改引 CheckMate 816、KEYNOTE-671 等原始随机试验。Penh 全文当作气道力学指标使用，却未提其受呼吸模式、体温与体位影响、并非气道阻力替代的公认局限，应在方法或限制中说明。生成式 AI 使用已声明（语言编辑），符合期刊要求。

DeepSeek
