# 基于心肺运动试验的非小细胞肺癌患者术后肺部并发症预测模型｜Journal of Thoracic Disease，2026

**非全文批判（仅摘要+元数据）**

## 一、自称"术前"，却纳入术中变量

摘要目标是"develop a preoperative nomogram integrating CPET parameters"，用于术前预测术后肺部并发症；但五个预测因子为年龄、术中出血量、COPD、VO₂peak 与 VE/VCO₂ 斜率。术中出血量在切皮前不可知，模型因此在术前无法计算——这是模型定位与用途的自相矛盾。若要维持"术前"定位，应删该变量并重估性能；若保留，应改称"围手术期风险模型"，用途随之变为术后分层。

## 二、同一点估计给出两个不相容的置信区间

摘要写 C-index=0.790（95% CI：0.743–0.853），随后写 AUC=0.790（95% CI：0.605–0.829）。C-index 在二分类结局下与 AUC 等价，同一点估计不应出现宽窄差异如此之大的两个区间，且前者下限（0.743）高于后者下限（0.605）0.14。至少一处抄录或计算有误，须订正；该区间也直接决定"acceptable discrimination"的判断——若真为 0.605–0.829，下限已接近随机。

## 三、建模流程与事件数均未交代

摘要称"independent risk factors were identified through univariate and multivariate stepwise logistic regressions"，但未给单因素入选阈值（P<0.05 还是 <0.1）、逐步法方向与停止规则、共线性检查，也未给最重要的自由度信息：PPC 发生率与事件数。没有事件数就无法算每变量事件数（EPV）。607 例若 PPC 发生率在 10%–20%，事件数约 60–120，五个因子含连续变量与哑变量，EPV 处于边缘区间。

## 四、"验证队列"的性质未定义

摘要同时出现"in the validation cohort"与"internal validation"，却未给划分方式：按时间、随机还是 bootstrap/交叉验证？三者对乐观偏倚的校正差别很大。校准也只有"calibration plot showed strong agreement"，缺斜率、截距、Hosmer-Lemeshow 与 Brier 评分——区分度与校准是预测模型的两条腿，后者目前只有图形。

## 摘要未交代的项

- PPC 定义标准、发生率与事件数：无法核实（需全文）
- 训练/验证集划分方式与是否 bootstrap 校正：无法核实（需全文）
- 单因素阈值、逐步法规则与共线性处理：无法核实（需全文）
- 校准斜率/截距、H-L 检验与 Brier 评分：无法核实（需全文）
- 模型系数、截距与列线图计分规则：无法核实（需全文）
- 缺失数据处理与 CPET 未完成者排除：无法核实（需全文）
- 决策曲线、图表与数据可得性：无法核实（需全文）

DeepSeek
