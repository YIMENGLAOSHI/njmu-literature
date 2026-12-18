# 多模态 DTI-ALPS 与海马微结构特征揭示阿尔茨海默病进展中的阶段特异性通路 · Frontiers in Aging Neuroscience · 2025
**非全文批判（仅摘要+元数据）**

## 三条核心问题

**1. 横断面数据被写成"轨迹"与"分期"（pass2）。** 标题的 "stage-specific pathways"、目标段的 "staging AD progression"、结论段的 "biomarker trajectories" 与 "hierarchical staging model"，共同把三组同期比较表述为随时间推进的过程。横断面只能给出组间差异，无法确定个体层面的变化顺序；要支持"轨迹"需纵向随访或独立样本验证。这一越界写在标题里，影响面最大。

**2. ALPS 其实不能区分 HC 与 MCI，却被写成"区分症状前阶段"（pass1、pass2）。** 结果段第 1 句的 ALPS 为 1.31 ± 0.12（HC）→ 1.26 ± 0.09（MCI）→ 0.87 ± 0.19（AD），显著性只标在 "p < 0.001 for AD vs. HC/MCI"。HC 与 MCI 仅差 0.05 且未见显著标注；结论段第 1 句却称 "DTI-ALPS distinguishes symptomatic AD from preclinical stages"。严格读，ALPS 的用途是"区分 AD 与非 AD"，与"早期识别"方向相反，最易被引者误读。

**3. "平台期"由不显著的比较推出，且数字报告自相矛盾（pass1、pass3）。** 第 2 句称 FA 降低在 MCI 即 "plateaued ... without further progression"，实为把"MCI 与 AD 未达显著"当作"两者相同"，却无等效性检验或置信区间，每组仅 18–22 人。与此同时，左右侧 FA 同为 0.57 ± 0.11、MD 只给点值无离散度、单位写作 "pg./mL"，三种报告粒度并存；AD 与 HC 的 ALPS 相差 0.44、MCI 与 HC 仅差 0.05，却共用同一个 "p < 0.001" 的表述，把最有信息量的量级落差抹平了。

## 可信度评级

**中。** 一句话判断：指标组合有新意，但"分期/轨迹"的框架需降级为组间差异，ROC 结论须补验证。

理由：把 DTI-ALPS（血管周围间隙扩散）、海马分区扩散张量与 CSF 三项放在同一批 60 人里比较，并给出可读的方向性差异（ALPS 在 AD 期陡降、FA 在 MCI 期已触底、MD 右偏进展），这种"不同指标在不同阶段饱和"的观察本身是有价值的假说来源；样本按 HC/MCI/AD 三段配比也较整齐。扣分来自三处：设计层面只能支持横断面关联却使用轨迹语言；统计层面 ROC 无 AUC、无验证，却被称作 "clinically actionable"；报告层面存在左右 FA 数值完全相同这类需要核对的疑点。整体属于"值得跟进、不能直接引用结论"的一类。

## 无法核实清单

- 年龄、性别、教育年限的组间分布与匹配方式
- MCI/AD 的诊断标准与 HC 的生物学排除依据
- 扫描仪型号、b 值、方向数、体素大小等序列参数
- DTI-ALPS 的 ROI 放置方法（手动/自动）与 ICC
- 海马 ROI 覆盖范围、部分容积效应与自由水校正
- 协变量处理（ANCOVA）、球形校正、多重比较的分母
- 各比较的效应量与置信区间
- ROC 的 AUC、95% CI、阈值、敏感度/特异度与验证方式
- MMSE、MoCA 各组分值；p-tau181 与 Aβ42/40 比值
- 是否存在纵向随访或独立验证样本
- 伦理批号、数据可得性、分析软件与版本

## 最关键的三条修改建议

1. **把"轨迹/分期"降级为"组间差异"**：标题改为 "Stage-Associated Differences" 或 "Cross-Sectional Comparison"，摘要中删除 trajectories 与 staging model；确需保留"阶段"一词时，须加注"横断面推断，未经纵向验证"。
2. **重写 ALPS 的结论句**：改为"ALPS 可区分 AD 与 HC/MCI，但在 HC 与 MCI 间未见显著差异"，并给出 HC vs MCI 的效应量与检验结果；同时把"early detection"相关暗示一并删除。
3. **补齐统计与数字报告**：ROC 报告 AUC 及 95% CI、约登阈值、敏感度/特异度，并做 bootstrap 内部验证；统一 FA、MD、ALPS 的报告粒度（均为 mean ± SD）；核对左右 FA 完全同值的原因，并修正 "pg./mL" 与以 P 值替代效应量的写法。

DeepSeek
