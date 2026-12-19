# 中国绝经后女性皮下水性黄体酮的群体药动学模型：以机器学习辅助协变量筛选（*European Journal of Drug Metabolism and Pharmacokinetics*，2026）
证据基础：全文（*European Journal of Drug Metabolism and Pharmacokinetics*，2026;51:773–784；DOI: 10.1007/s13318-026-01048-4）

## 第二遍：证据强度与结论边界

### "98.9% 达到 10 μg/L"这一数字几乎完全由 ωCL=0.0131 决定

稳态平均浓度 Cavg,ss = AUCss/τ = 剂量/(CL·τ)，与分布参数无关；因此"多大比例达到阈值"只取决于 CL 的中位数（79.2 L/h）与其个体间变异。表 2 给出的 ω²CL 为 0.0131，对应 CV 约 11.5%；在此离散度下，中位数 13.3 与阈值 10 之间相隔约 2.5 个对数标准差，98.9% 是算术上的必然结果，而不是模型对真实人群的发现。更关键的是，V 的 IIV 被固定为零、OMEGA 无协方差项，模拟人群的暴露分布被人为压窄。作者把 98.9% 写成"model-based simulations support … over 96% of the population achieving the therapeutic threshold"，实际是把一个受模型设定支配的数值当成了人群事实。

### 单次给药模型外推到每日给药，线性与时间不变性都只是假设

全部数据来自单次 25 mg 皮下注射、采样至 96 h；稳态模拟假定药动学线性、无时间依赖、无累积引起的清除率改变。文中没有任何多剂量数据来验证这三条。讨论提到"steady state was achieved after three doses"，这是模拟的产物，不是观测。若 CL 在重复给药后因蛋白结合竞争或肝血流改变而偏移，稳态 Cavg 与 98.9% 会同步偏离。此类外推在 popPK 报告里必须显式写明"未经多剂量数据验证"，而摘要与结论把它写成了"supporting the 25 mg once-daily regimen"。

### 用 popPK 的 Frel 去"稳健支持生物等效"，是把两种方法混为一谈

结果与讨论都强调"fixed effect of the formulation on Frel was estimated at −0.0461 … relative bioavailability of 95.49%, highly consistent with the GMR of 95.57% … which robustly supports the bioequivalence of the two formulations"。生物等效性的判据是 ANOVA 所得 GMR 的 90% 置信区间落在 80%–125% 内，而不是点估计与模型参数的一致性。文中既未给出该 90% CI，也未给出例数、对数转换与序列效应检验，且 BE 分析本身已另文发表（文献 21）。popPK 估计与 ANOVA 点估计吻合只能说明两者不矛盾，不能替代监管意义上的等效判定。

### 健康绝经后妇女到 ART 人群之间的生理落差没有被量化

纳入标准是 40–65 岁、末次月经 ≥12 个月、体重 ≥45 kg、BMI 19–30 kg/m² 的健康女性；目标人群则是接受辅助生殖、使用外源性雌激素准备内膜、可能同时使用其他激素的患者。作者以"postmenopausal endogenous progesterone 0.2 ± 0.1 μg/L"论证基线可忽略，这一步是恰当的；但黄体酮在血中与 CBG、白蛋白结合，外源性雌激素会改变结合蛋白水平，肝清除也可能不同。讨论只用"whether their drug disposition … differs … remains unknown"一句带过，而摘要的结论"supporting the 25 mg once-daily regimen for luteal phase support"没有这句限定。

### ML 相对传统筛选的优势在本文中并未被检验

作者用一段篇幅比较 ML 与 Pearson 相关（10 个显著关系，6 个重叠，ML 未保留 height×CL2、BMI×V/V2/CL2），结论是"ML screening was more selective than univariate correlation without introducing false negatives"。但"更少"与"更准"是两件事：没有模拟数据来定义真阳性，就无法计算灵敏度与特异度，"without introducing false negatives"这一句在无金标准的前提下不可验证。文中还自承 SHAP 的全局归一化"mathematically diluted the physiological dominance of clearance"，导致身高对 CL 的既有真实效应被排到低位——这恰好说明 ML 排序不能作为取舍依据，而作者的应对是"interpret ML outputs based on pharmacological plausibility"，即回到人的先验判断，ML 的中介作用因此被削弱。

### 保留协变量与"临床意义有限"的结论同时成立，逻辑上自相矛盾

最终模型保留了身高对 CL、体重对 V2/CL2 三个效应（p<0.01），随后以"10th/90th 百分位仅使 AUCss 变化 10.8%/7.0%、Cmin,ss 变化 22.4%/13.6%"与"n≤50 时筛选偏倚可使系数高估两倍"为由，判定其"actual clinical significance is considered limited"。若确实认为这些效应不可信，正确做法是从最终模型中移除并比较（作者做了这一步：基础模型模拟得 13.2 μg/L、98.2%，与 13.3、98.9% 几乎相同），那就应直接把无协变量的基础模型作为最终模型；保留不可信的参数再声称其不重要，会使模型在外部应用时携带无法解释的指数（2.26 与 2.45）。

### 10 μg/L 阈值的证据层级低于它在文中获得的分量

作者把 10 μg/L 作为"threshold for adequate luteal support"，引用 ASRM 委员会意见（文献 23）与两项观察性研究（文献 37、38）。这两项研究是 ART 人群中的血清孕酮与活产率关联，属观察性证据；而本文的模拟人群是健康绝经后妇女、且计算的是 24 h 平均浓度而非取卵日或移植日的单点血清值。把"平均值"与"当日单点值"两个不同量纲的指标对齐，再将 98.9% 解读为"足以维持黄体支持"，跨了两层：一层是人群，一层是暴露指标。

### 结论边界

可以支持：中国健康绝经后女性单次皮下注射 25 mg 水性黄体酮后，浓度—时间曲线可由带吸收迟滞的二室模型描述（CL/F 79.2 L/h、V/F 307 L、CL2/F 203 L/h、V2/F 676 L、Ka 2.02 h⁻¹、Tlag 0.139 h），bootstrap 500 次收敛，VPC 在 0–48 h 内基本覆盖观测分位数；两种制剂的 Frel 比值 95.49% 与 ANOVA 的 95.57% 一致。不能支持：25 mg 每日一次可使 98.9% 的 ART 患者达到有效黄体支持浓度；ML 筛选优于传统方法；保留的三个协变量效应具有生物学可解释性（指数 2.26 与 2.45 与异速增长理论不符）。

### 无法核实（需补充材料）

- 多剂量给药后的实测稳态浓度（用于验证线性外推）；
- 生物等效性分析的 GMR 90% 置信区间；
- 模拟人群协变量分布的来源与设定；
- 剔除协变量后模型预测在 ART 人群中的偏差方向；
- 10 μg/L 阈值在皮下给药途径下的适用性依据；
- ML 与 SCM 在模拟数据上的灵敏度/特异度比较；
- 是否存在未纳入的合并用药（如外源性雌激素）对蛋白结合的影响。

DeepSeek
