# pass3 · 写作、报告规范与可复现性

> **【非全文批判（仅摘要+元数据）】** 只能审摘要层面；补充表、图与原始数据不可见，相关判断止于"摘要未呈现"。

**题名**：A combined proteomic and metabolomic analysis of the early aborted embryonic tissues with maternal COVID-19 infection.
**期刊**：Journal of Proteomics ｜ **年份**：2025 ｜ **DOI**：10.1016/j.jprot.2025.105383

**证据基础：仅摘要与元数据（非全文批判）**

## 一、摘要结构

非结构化长单段加一段 SIGNIFICANCE 说明，无背景／方法／结果／结论小标题。方法、结果与推论交织在同一段内，"we collected""as a result""our findings"之间缺乏过渡，读者需自行切分。该刊要求 SIGNIFICANCE 段，作者写了，但与正文大量重复（COVID-19 传播现状、重复感染难避免），信息增量低。

## 二、数字一致性

15／15、30 例、311 个差异蛋白、359 个差异代谢物，彼此无矛盾。但组学摘要的关键数字不应只是计数，还应包括 FDR、倍数变化范围与富集显著性，这些全部缺失，故数字虽自洽却不足以核验。

## 三、术语与缩写

- "UHPLC-MS/MS 和 LC-MS/MS"并列书写，二者实为同一色谱—质谱体系的不同缩写，读者无法判断哪一侧用于蛋白、哪一侧用于代谢，属表述不清。
- "hub proteins"未给判定标准（度中心性阈值、MCC 算法还是 MCODE 模块）。
- "down-regulating trend"含糊：是统计显著的下调，还是未达显著的趋势？两者在结论解释上差别很大。
- DEP、PPI、KEGG 未作缩写定义即使用，规范度一般。

## 四、注册号与数据可得性

无注册号，无数据可得性声明。蛋白组与代谢组原始数据本应存入 PRIDE、MetaboLights 等公共库并给出登录号，这是组学论文的通行要求；摘要未见任何承诺，是可复现性上的最大缺口。

## 五、参考文献与格式

摘要层面不可见，无法核实（需全文）。文字层面存在明显校对问题：SIGNIFICANCE 段中"hard to avoid"与"complicated to avoid"重复表达同一意思；末句出现"complex mechanism COVID-19 COVID-19-associated"这样的词语重复，提示编校把关不严。

## 六、选择性呈现

只报显著富集通路与"最显著"结果，未报阴性或未富集结果；"thermogenesis 最显著"与"cofactors biosynthesis 双组学共同富集"两个结论并列呈现，却未说明二者关系与优先级，读者难以判断作者真正主张哪条主线。

## 七、可复现性总评

以摘要判断，可复现性低：阈值、校正方法、验证手段与数据存放四项要素皆缺，他人无法重建同一差异列表。

DeepSeek
