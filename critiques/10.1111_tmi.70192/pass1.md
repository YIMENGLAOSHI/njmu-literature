# 南京市国家集中带量采购政策实施后降糖药使用与支出趋势：中断时间序列分析｜Tropical Medicine & International Health，2026

**非全文批判（仅摘要+元数据）**

## 一、ITS 的模型设定与批次口径均未交代

ITS 的核心是分段回归：每个政策点需同时估计水平变化与斜率变化，并交代模型形式（是否含逐步导入期、是否分批次单独建模）。摘要只写"interrupted time series (ITS) analysis was conducted to evaluate the impact of five policy implementation batches"，未给任一批的实施月份、观察窗口长度与过渡期设置——集采执行前的备货与执行后的库存消化通常造成 1–3 个月滞后。批次口径亦需澄清：称评估"five batches"，随后又讨论"the insulin-focused sixth batch"，第六批是否纳入同一模型，摘要无法自证。

## 二、自相关与季节性一字未提

2016 年 1 月至 2022 年 12 月共 84 个月度观测，月度采购序列几乎必然存在一阶自相关与季节性（额度重置、春节、年底冲量）。ITS 若不校正自相关（Durbin-Watson、Breusch-Godfrey、Prais-Winsten 或 ARIMA 误差）并纳入月份项，标准误会被系统性低估、显著性被夸大。摘要未见相关表述。

## 三、因变量构造与变换不可复算

"expenditures grew annually by 9.1%, but declined by 12.4% per year"这类年化百分比通常来自对数线性模型或相对基线换算，但摘要未说明因变量是对数支出还是支出/DDDc、是否分别建模、基线取哪一段；"unit costs decreasing by 36.5%"亦未说明是 DDDc 还是单支价格。ATC/DDD 侧三个关键点同样缺：所用 WHO 版本、胰岛素 DDD 以国际单位计（难以反映真实用量）、DDDc 是否含医院加成与集采返利。
## 四、分母与人群规模缺失

未用 DDD/每千人/天等标准化群体指标，也未报纳入机构数与覆盖人群。在患者数与处方结构同时变化的 7 年里，缺分母意味着"用量下降"无法与"患者数变化"区分。

## 摘要未交代的项

- 各批实施月份、观察窗口与过渡期：无法核实（需全文）
- 模型形式、自相关校正与季节项：无法核实（需全文）
- 因变量变换、基线定义与各批效应量（95% CI、P 值）：无法核实（需全文）
- ATC/DDD 版本与 DDDc 计价口径：无法核实（需全文）
- 机构数、覆盖人群与 DDD/千人/天：无法核实（需全文）
- 阴性对照、平行趋势检验与敏感性分析：无法核实（需全文）

DeepSeek
