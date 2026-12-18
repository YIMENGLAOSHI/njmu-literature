# 近脑室白质高信号的空间定位与阿尔茨海默病认知关联：双队列研究（Topography of Juxtaventricular white matter hyperintensities and cognitive associations in Alzheimer's disease: a dual-cohort study）· European Radiology Experimental · 2026
证据基础：全文

## 一、招牌指标没有任何量化验证

全文的核心变量是 JVWMH 体积，而它的可靠性只有一句"由一名受训评分者目视检查解剖合理性"（Methods, MRI processing and WMH segmentation 之后一段，PDF 第 4 页）。所报 ICC 0.843 与 0.813 是自动化系统与两名放射科医师之间关于 Fazekas 分级的一致性，只覆盖 PVWMH 与 DWMH；作者自己也承认 JVWMH 无法用视觉量表验证。于是全文最关键测量既无重测信度、无与手工勾画的一致性、也无切点敏感性分析，而分区界值（≤3 mm、3–13 mm、≤4 mm）本身是任意设定。方法学上应先证测量、再谈关联。

## 二、判别效能只有 β，没有 AUC

摘要称 JVWMH"显著区分"CI 与 CN，结果却只给 β 与 Nagelkerke 伪 R²（Table 2，PDF 第 8 页），没有 AUC、没有敏感度与特异度、没有校准曲线。伪 R² 0.749 出现在 n=82、CI 58 例的记忆门诊队列，属典型过拟合量级。以"判别"为卖点的研究不给判别指标，读者无法判断增益大小，也无法与既有标志物比较。

## 三、7 个事件拟合 9 个预测变量

AIBL 随访队列 84 人中仅 7 人 MMSE 下降 ≥3 分（Results, PDF 第 6 页）。Table 4 的 Block 3 同时纳入年龄、性别、ICV、随访时间、基线 MMSE、JVWMH、PVWMH、DWMH、JCWMH 与两个 Fazekas 评分，事件数与变量数之比远小于 1，估计必然不稳定。更奇怪的是结局是二分类的"是否下降"，却用层次线性回归拟合（Table 4 脚注：Dependent variable: cognitive status according to a decrease in MMSE scores）。由此得出的 β=0.773、p=0.005 不宜作为证据使用。

## 四、中介分析的数值自相矛盾

中介结果写作：总效应 c=0.00（p<0.01）、直接效应 c′=0.003、间接效应 a×b=0.058、中介比例 12.06%（Results, PDF 第 7 页；Fig. 5）。若总效应为 0，间接效应不可能大于总效应；按所报数字反推，间接效应约为总效应的十九倍。三组数字不可能出自同一个模型，这一节只能视为报告错误，其结论不应被任何综述引用。

## 五、逐步法与未校正的 p 值

Logistic 模型"用逐步法保留显著预测变量"（Table 2 脚注），同表又逐个报告 p 值。逐步选择会使留下的变量效应量与 p 值同时乐观偏倚，且未说明进入与剔除阈值。作者声明"在每个分析族内做 Bonferroni 校正"（Methods, Statistical analysis），但正文与各表中没有任何校正后 p 值，所有"p<0.01"均为原始值。

## 六、分层方式与协变量集

JVWMH 连续变量按 27/73 百分位三分后做双因素方差分析（Methods, PDF 第 5 页），人为三分既损失效能，也使"Aβ 与 JVWMH 无交互"（p=0.841、0.074）成为低效能下的阴性结果。协变量只有年龄、性别与 ICV；高血压、糖尿病、受教育年限均未进入模型，而教育对 MMSE/MoCA 的影响与本研究的效应量同级，属明显的未控制混杂。

DeepSeek
