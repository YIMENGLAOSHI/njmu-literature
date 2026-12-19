# 中国绝经后女性皮下水性黄体酮的群体药动学模型：以机器学习辅助协变量筛选（*European Journal of Drug Metabolism and Pharmacokinetics*，2026）
证据基础：全文（*European Journal of Drug Metabolism and Pharmacokinetics*，2026;51:773–784；DOI: 10.1007/s13318-026-01048-4）

## 第一遍：研究方法与统计

### 结构模型用 AIC 选、残差模型用 BIC 选，而全文没有任何一个信息准则的数值

方法写"One-, two-, and three-compartment models … were compared"，二室因"lowest Akaike information criterion"被选中；残差误差则"the proportional error model was selected over the additive and combined models based on the lowest Bayesian information criterion"；引入 Tlag 的依据是"a substantial drop in the −2 log-likelihood"。三项判据各不相同，且 AIC、BIC、−2LL、ΔOFV 的具体数字一个都没有给出，只放在补充表 S1 里。结构模型的取舍应统一用似然比检验并报告 ΔOFV 与自由度，否则读者无法判断二室相对一室的改进是 30 个单位还是 3 个单位。

### 交叉设计没有设定 occasion 间变异，中心室的 IIV 还被固定为零

数据来自同一受试者两周期、两种制剂的交叉试验（洗脱 14 天），同一人贡献两段浓度曲线，属于典型的多次给药/多occasion结构。最终模型的 OMEGA 为对角阵，"without covariance terms"，表 2 只列出 ω²Ka、ω²CL、ω²CL2、ω²V2、ω²Tlag 五项，并明确写"the interindividual variability on V fixed to zero"。交叉设计至少应设 IOV（occasion 或 formulation 层面的 η），否则两周期间的清除率漂移会被并入残差，使个体间变异被低估、参数 RSE 偏小（表 2 中 CL 的 RSE 仅 1.8%）。

### 保留的两个协变量指数在量级上与异速增长理论冲突

表 2 的三个协变量系数为 Weight×V2 = 1.36（95%CI 0.82–1.84）、Weight×CL2 = 2.45（1.19–3.71）、Height×CL = 2.26（1.07–3.38）。按异速增长理论，清除率的体重指数应在 0.75 附近、体积在 1.0 附近；这里 CL2 对体重的指数为 2.45、CL 对身高的指数为 2.26，均远超理论范围，且两个区间都跨过 1（即包含"无效应"）。作者自己引用的 Ribbing 与 Jonsson 结论正是"n≤50 时协变量系数可能被高估两倍以上"，本文的指数恰好像这种高估的实例，却在 p<0.01 下被保留。

### 机器学习以 EBE 为结局，而 Tlag 的收缩率高达 31.2%

ML 的预测目标是 ηV、ηCL、ηV2、ηCL2、ηKa、ηTlag 六个经验贝叶斯估计。表 2 报告的收缩率为 7.4%（Ka）、5.7%（CL）、5.9%（CL2）、7.8%（V2）、31.2%（Tlag）。EBE 在收缩率高时向 0 塌缩，协变量与 η 的相关性随之被稀释；Tlag 的 31.2% 已属"不可用于个体层面推断"的水平，而 Tlag 恰恰是本文引入以改善拟合的关键参数，其协变量（制剂对 Tlag 的影响）的 ML 排序因此不可靠。方法部分没有讨论收缩率对筛选的影响，也没有用经验贝叶斯估计之外的条件加权残差或个体参数作敏感性分析。

### 摘要称"高预测性能"，全文没有任何性能指标

摘要写"The ML ensemble demonstrated high predictive performance"，讨论写"EBE-based machine learning methods perform as well as or better than SCM"。但全文没有给出任何 R²、RMSE、MAE、交叉验证误差或与 SCM 的头对头比较结果；所谓"better than SCM"是引用文献 19、27 的结论，不是本研究的结果。10 折交叉验证仅用于正则化超参数调优（"internal tenfold cross-validation"），不是模型性能评估，也没有留出测试集。以 n=50、6 个自变量、6 个结局（共 36 个关系）做变量筛选，缺少独立的性能评估意味着"高预测性能"无法被检验。

### 样本量与候选关系数量不匹配，筛选的多重性未处理

50 例受试者、1393 个浓度点，协变量筛选面对 6 个连续变量（年龄、身高、体重、BMI、ALT、AST）与 6 个 η 的组合。自适应 LASSO 以 1000 次 bootstrap 的 >80% 保留率作稳定性判据，这一步是合理的；但随后"eight candidate covariate–parameter relationships"进入逐步法，前向 p<0.01、反向 p<0.001，两次检验的 α 未按候选数校正。作者用 Pearson 相关得到 10 个"显著"关系（p<0.05，补充图 S2）作为对照，同样未校正。最终"ML 比单变量相关更少假阳性"的论断因此建立在两个都未校正的筛选之上。

### BLQ 的处理与样本数前后对不上

结果段先写"a total of 1393 concentration observations were included"，随后写"After excluding pre-dose BLQ observations, the final dataset comprised 1393 quantifiable plasma concentrations"——排除前后是同一个数字。方法只写"Any sample with a concentration below the LLOQ was handled in accordance with prevailing bioanalytical guidance"，没有说明用 M1（忽略）、M3（按 LLOQ/2 赋值）还是 M6/M7 法；结果又提到"only two measurable samples at 72 h and all samples BQL at 96 h"，说明末端大量 BLQ。末端数据的处理方式直接决定终末相与 V2、CL2 的估计，这一处缺失使 676 L 的 V2 无法被复核。

### 稳健性的判据是循环论证

bootstrap 写 500 次重抽样、全部收敛，"All typical parameter values from the final model fell within the 95% confidence intervals of the bootstrap estimates"。bootstrap 分布以点估计为中心，点估计落在其自身的 95% 区间内几乎是必然事件，这不构成稳健性证据。真正需要报告的是 bootstrap 相对原始估计的偏移（bias）与失败率，以及各协变量效应在重抽样中的符号一致性；文中均未给出。此外 VPC 未做预测校正（pcVPC），而模拟与观测的给药方案一致，这一点尚可接受，但末端相"prediction intervals slightly wider"被解释为"predictions … conservative"，属于对不利结果的单向解读。

### 无法核实（需补充材料）

- 一室、二室、三室模型的 AIC/BIC/−2LL 具体数值与 ΔOFV；
- 是否设 occasion 间变异或制剂层面的 IOV，为何将 V 的 IIV 固定为零；
- 协变量指数的选择依据（幂模型指数是否约束在生理范围内）；
- ML 的交叉验证误差、R²、RMSE 与留出集表现；
- 各 η 的收缩率对 ML 筛选的具体影响（敏感性分析）；
- 前向/反向逐步法的多重性处理；
- 1393 个样本在排除前剂量 BLQ 前后的实际数目；
- 末端 BLQ 的处理方法（M1/M3/M6/M7）；
- 未做多剂量给药验证线性药动的依据；
- 1000 例虚拟人群的协变量分布如何设定（是否重抽样自 50 例）。

DeepSeek
