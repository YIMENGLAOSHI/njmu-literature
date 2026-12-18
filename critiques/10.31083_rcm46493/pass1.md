# A Novel ApoB/ApoA1 Ratio-Integrated Nomogram to Predict Cardiogenic Shock After Acute Myocardial Infarction（整合 ApoB/ApoA1 比值的新列线图预测急性心肌梗死后心源性休克）｜Reviews in Cardiovascular Medicine，2026
证据基础：全文

## 第一遍：方法与统计

### 一、结局定义把"治疗决策"当成了终点

2.1 节把心源性休克定义为"持续低血压（SBP<90 mmHg）＋低灌注体征＋容量充足，且建议植入 IABP"。这一定义带来三重问题：其一，终点包含医师决策（谁"被建议"上 IABP），存在指征偏倚与中心习惯依赖；其二，排除标准第 1 条剔除"入院前已休克"者，故模型实际预测的是"住院期间新发 CS"，标题的 post-AMI 掩盖了这一限定；其三，纳入标准是 ACS（含不稳定心绞痛），标题与摘要却统一写 AMI，口径与人群不一致——51% 为 STEMI 的队列里，不稳定心绞痛患者是否计入 CS 风险，全文未单独说明。

### 二、样本与事件数

训练 1515、内部测试 649（合计 2164，与 7:3 拆分相符），但事件数只在 Table 2 出现：训练集 105 例（6.9%）；测试集事件数全文未见。21 个候选变量对 105 个事件，EPV≈5，低于常用的 10 这一门槛；再叠加 LASSO 筛选与同一数据集内的 logistic 重拟合（未加惩罚），乐观偏倚几乎不可避免。全文无 bootstrap 内部校正、无收缩系数、无 optimism 校正后的 AUC，也无模型完整方程（系数见 Supplementary Table 1，正文未核对）。

### 三、"验证"实为随机拆分

2.3 节写 "randomly divided into training and validation sets in a 7:3 ratio"，3.3 节却称 "when applied to independent datasets"、"consistent generalization across different datasets"。同一中心、同一时间窗内的随机拆分属内部验证，不能支持"独立样本"与"泛化"的表述；这句话的技术含量被文字抬高了。

### 四、核心命题缺直接检验：增量价值

模型 AUC 0.839（95% CI 0.799–0.879）与 0.832（0.776–0.889）；而 Fig. 3 显示 ApoB/ApoA1 的单变量 AUC 在全部预测因子中最低（0.566，95% CI 0.502–0.630，下限贴近 0.5）。作者据此称该比值 "adds significant prognostic value beyond conventional parameters"，但全文始终没有"去掉该比值的模型"的 AUC、似然比检验、NRI 或 IDI。增量价值是本研究的立题理由，却是唯一没有被直接检验的量。

### 五、其余统计细节

Table 1 对 34 个变量逐一做假设检验，p=0.046（中性粒细胞）被写作显著差异，未做多重比较校正，却同时下结论 "cohorts demonstrated substantial baseline consistency"；校准只给曲线图，未给校准截距/斜率，也无 Hosmer-Lemeshow；DCA 未给阈值区间与净获益数值；缺失值处理仅以"缺少关键数据"作为排除标准，未报缺失比例。软件写作 "R 4.2.2 and MSTATA (www.mstata.com)"，后者无法核实。

### 六、选择流程与"基线可比"的检验对象

Fig. 1 给出从 ACS 入院到纳入的流程图，但正文与摘要均未给各排除原因对应的例数。剔除 eGFR<30、活动性肿瘤、非阻塞性冠脉、缺造影报告等条件后，入组人群已是"能做冠脉造影、能进入 CCU 评估 IABP"的选择性人群，基线事件率仅 6.9%，而模型正是为这一低风险人群开发的，外推时须先说明这一点。更值得注意的是 Table 1 的比较对象：作者比较的是随机拆分后的训练集与测试集——在随机拆分下这两半必然相似，用 34 个变量的假设检验来证明"队列同质性"没有信息量，真正需要比较的是"纳入者与排除者"，因为后者决定选择偏倚的方向。

DeepSeek
