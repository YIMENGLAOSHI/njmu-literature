# pass3 · 写作、报告规范与可复现性

> **【非全文批判（仅摘要+元数据）】** 只能审摘要层面；补充表、模型代码与参考文献不可见，相关判断止于"摘要未呈现"。

**题名**：Environment pollutants exposure affects the endogenous activation of within-host Mycobacterium tuberculosis.
**期刊**：Environmental Research ｜ **年份**：2023 ｜ **DOI**：10.1016/j.envres.2023.115695

**证据基础：仅摘要与元数据（非全文批判）**

## 一、摘要结构

采用 Objective／Methods／Results／Conclusions 四段式，结构规范，是该刊此类研究的标准写法。方法段一句交代设计、一句交代暴露、一句交代模型，压缩得过紧，导致关键设定（暴露评估、协变量）无处安放。

## 二、数字一致性

点估计与 95% CI 齐备，是本文规范性的加分项。但两处表达不一致：其一，PM₁₀、PM₂.₅、SO₂、NO₂ 四者的"最大效应"分别落在 0-12、0-12、0-8、0-9 月，摘要未说明滞后窗是预先设定还是逐窗筛选后取极值；其二，O₃ 表述为"maximum reduction of MTBMR was 6.18% (95% CI: -9.24, -3.02)"，同一句里既用"reduction"（方向已含于文字）又用负值区间，符号与措辞重复表达，读者需自行换算，属可读性缺陷。

## 三、术语与缩写

- MTBMR 为本文自定义缩写，先给全称再缩写，处理得当。
- "endogenous activation"与"endogenous reactivation"在摘要中交替使用，指同一过程，术语漂移。
- 以"reproductive state／reproductive activity"描述细菌，非微生物学常规表述（通常用 replication、growth、metabolic activity），且易与宿主生殖混淆，属用词不当。

## 四、注册号与数据可得性

无研究注册，无数据可得性声明。WGS 数据本可存入公共核酸数据库，或至少声明可向作者索取，摘要未提。

## 五、参考文献与格式

摘要层面不可见，无法核实（需全文）。"Here, for the first time"置于方法段句首，修辞色彩重，与本段其余中性描述不协调。

## 六、选择性呈现

摘要只报告显著的污染物与"多污染物模型结果相似"一句，未提任何阴性或不显著结果，未报未校正模型与校正模型的对比，也未报复发终点的分析结果。在多污染物、多滞后的分析空间里，只呈现极值而隐去分布，是典型的择优呈现，会显著放大读者对效应大小的印象。

## 七、可复现性总评

以摘要判断，可复现性低：暴露评估方法、模型形式与滞后选择规则三项均缺，他人无法重建同一分析。

DeepSeek
