# 用血池 CT 衰减推算的合成心肌细胞外容积分数鉴别心力衰竭的可行性（*The International Journal of Cardiovascular Imaging*，2026）
证据基础：全文（*The International Journal of Cardiovascular Imaging*，2026;42:465–474；DOI: 10.1007/s10554-026-03628-6）

## 第一遍：研究方法与统计

### 高 R² 由公式结构决定，不构成一致性证据

sECV 与 cECV 的差别只有最后一个因子：两者共用同一个 ΔHU 比值（心肌 LE−CS 除以血池 LE−CS），只有 (1−HCT) 被替换为 (1−sHCT)。因此两者的相关必然很高，R² 0.9 以上是代数结果而非测量学结论。真正需要看的是 sHCT 的估计精度：派生队列（n = 207）里，以血池 CT 值预测 HCT 的线性回归 R² 仅 0.39（LV）、0.42（RV）、0.36（AO），斜率 0.75、0.75、0.62。用解释度不足一半的回归去替代实测 HCT，再用"与 cECV 高度相关"证明替代可行，这一步在逻辑上绕过了误差传递。要证明可互换，需要 Bland-Altman 的偏倚与一致性界限，而不是相关系数。

### 摘要与结果给了两套 R²

摘要写"sECVLV, sECVRV and sECVAO showed strong correlations with cECV (R²=0.96, 0.97, and 0.93)"；结果段的对应句是"In the validation cohort, the R2 between cECV and sECVLV, sECVRV, sECVAO were 0.93, 0.95 and 0.86 (Fig. 3)"；讨论再写一次"exhibited a R2 of ≥ 0.86"。三个位置三套数字，且摘要的最低值 0.93 高于结果段的最低值 0.86。图 3B 是这两组数字的唯一来源，图注只有"Comparison of sECV fractions with cECV fraction"一句，未标出拟合方程、样本量与坐标单位。按摘要的 0.96 与按结果的 0.86，对"能否替代"这一问题的支持力度并不相同。

### 阈值在同一批人身上选出来，又用同一批人评价

表 3 给出四个指标的 cutoff（cECV 32.16、sECVLV 30.97、sECVRV 32.74、sECVAO 31.55）、敏感度、特异度、精确率、F1 与准确率，全部来自 120 例验证队列本身。这是典型的最优截点内评价：截点按 Youden 指数挑出，随即在同一组数据上报告敏感度与特异度，必然乐观。全文没有对 AUC 给出 95% 置信区间，没有做 bootstrap 或交叉验证的乐观度校正，也没有任何独立样本。四个指标的 AUC 分别是 0.82、0.80、0.79、0.80，两两之间用 DeLong 检验得到"all P > 0.05"，但这四个指标共享分子与分母，检验的是几乎同一组排序，P 值大于 0.05 是预期结果。

### 对照组是"被送来查冠脉"的人，鉴别任务被简化

非 HF 组的纳入条件是 BNP < 100 pg/mL 或 NT-proBNP < 300 pg/mL，其 LVEF 为 66.07 ± 5.28%，HF 组为 47.73 ± 15.39%。也就是说，被比较的两组在临床上极易区分，AUC 0.82 描述的是"病人 vs 健康查体者"，而不是"呼吸困难患者中 HF 与非 HF 的鉴别"。真正的临床场景需要在射血分数保留、BNP 灰区的人群中区分，本文没有这样的亚组，也未报告 HF 组中 HFpEF（LVEF ≥ 50%）占多少。作者在局限性里只提了单中心与样本量，没有讨论谱偏倚。

### 两个队列来自不同人群，派生与验证之间存在结构性跳跃

派生队列是 2024 年 1–6 月做钙化积分的人，图 2 的示例患者注明"scheduled for orthopedic surgery who underwent CS and CCTA as part of the preoperative evaluation"，即非心脏择期手术前的筛查人群；验证队列是 2024 年 1 月至 2025 年 2 月的住院 HF 患者与 2024 年 8 月至 2025 年 3 月的非 HF 对照。两批人的年龄、合并症、HCT 分布都不同，而回归系数是在前一批上估的。派生队列的 HCT 为 39.99 ± 4.88%，验证队列 HF 组为 39.94 ± 5.09%、非 HF 组 39.87 ± 6.97%，范围都不宽——用窄范围估计的斜率外推到贫血或血液稀释患者，误差会被放大，文中未讨论。

### 影像测量只有一位读者、一个 ROI、没有重复性数据

方法写"In the derivation cohort, a radiologists with 5 years of experience measured the non-contrast CT attenuation values"（原文如此，单复数不一致），验证队列的测量者与是否盲法未交代。心肌 ROI 取室间隔中部、直径约 1 cm，非增强图像上室间隔边界本就不清（作者在局限性里承认"the myocardial septal wall is often difficult to visualize"），单次勾画的变异会同时进入分子与分母。全文没有 ICC、Bland-Altman 或第二位读者的复核数据，而这是 CT-ECV 类研究最基本的方法学门槛。5 分钟延迟扫描是否达到对比剂平衡，同样没有给出任何验证。

### 无法核实（需补充材料）

- 摘要与结果两套 R² 中哪一套对应图 3；
- 验证队列的测量者、年资与是否对 HF 状态设盲；
- 心肌与血池 ROI 的重复性（ICC、变异系数）；
- 派生队列与验证队列 HCT 的完整分布及贫血患者比例；
- 四个 cutoff 的选取规则（Youden 或其他）与 AUC 的 95% 置信区间；
- 是否有任何独立样本或交叉验证；
- HF 组的病因构成（缺血性、非缺血性、淀粉样变各多少）与 HFpEF 占比；
- 5 分钟延迟扫描是否达到平衡的验证数据；
- HCT 与 CT 检查的时间间隔分布；
- 两个队列的排除人数与流程。

DeepSeek
