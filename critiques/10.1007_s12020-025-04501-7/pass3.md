# 内脏脂肪指数与新发糖尿病的非线性关联：基于日本队列的回顾性分析（*Endocrine*，2026）
证据基础：全文（*Endocrine*，2026;91:88；DOI: 10.1007/s12020-025-04501-7）

## 第三遍：写作、报告规范与可复现性

### 按 STROBE 清点，随访与偏倚两章基本空白

队列研究需要交代的条目里，本文做到的是：数据来源（NAGALA 队列经 Dryad 获取）、暴露定义（VAI 公式，男女分列，单位写明）、结局定义（HbA1c ≥ 6.5%、FPG ≥ 7 mmol/L 或自报）、统计方法、基线表与主分析。缺的是：参试者流程图（多少次体检、多少人进入、多少人因何排除，只有一段文字）、随访时间与删失规则、失访者的特征、缺失数据的比例与处理、亚组与交互分析的方法学说明、以及任何敏感性分析。第 12 条（统计方法）里"three models"写清了调整变量，但没有写选择这些变量的依据。

### 表 1 与正文的 P 值互换了位置

正文写"individuals with higher VAI value exhibited lower levels of HDL-C (P = 0.003) and lower rates of the habit of exercise (P < 0.001)"。表 1 里 HDL-C 的 P 值是 < 0.001，Habit of exercise 的 P 值是 0.003。两个数字被对调了。这类错误不影响结论方向（两者都显著且方向明确），但它说明表格与正文没有做过逐项核对；同一篇里还有表 3 标题写成"Relationship between AVI and incident diabetes"（AVI 应为 VAI）、结果段"the association of AVI with the risk of diabetes"，同一个缩写有两种写法。

### 三张图的图注不足以独立阅读

Fig. 1 的图注只有"ROC analyses of predictive capacity of different indices related to obesity for incident diabetes"，没有列出三条曲线的 AUC 与置信区间（数值在正文里，0.652/0.584/0.597）。Fig. 2 的图注是"Kaplan–Meier event-free survival curve of incident diabetes based on VAI quartiles"，没有风险人数表、没有 log-rank 统计量。Fig. 4 的图注是"Subgroups analysis based on the Cox proportional hazard model"，没有给出各层的 HR 数值、事件数与交互作用 P 值。三张图都缺"读图所需的最小信息集"。

### 参考文献与论断的对应关系松散

引言第一段写"Adiposity and T2DM are significant public health concerns that are associated with severe morbidity and higher mortality rates1"，句末的"1"是上标残留而非引用编号；同一段以[2–5]支撑"adiposity … is the foremost factor"，其中 ref 4 是 Lee 等 2021 年关于"水性过敏原提取物冲击免疫治疗安全性"的论文，与肥胖和糖尿病无关。ref 16 是 Amato MC 等 2010 年提出 VAI 的原始文献，正文却写作"Marco C et al. proposed a novel sex-specific index"，把作者姓名的缩写顺序误读为姓名。以一篇 36 条参考文献的原创论文计，这类错配的比例偏高。

### 讨论中的因果语言超出横断面/回顾性设计

讨论写"VAI is a sensitive indicator of visceral obesity"、"Excessive visceral fat has been shown to contribute to the development of diabetes by producing cytokines that impede insulin action"，这两句本身是文献综述，但被放在本文结果之后，读起来像本文的发现。文章没有做任何影像学或细胞因子测量，局限性里也承认"imaging methods were not employed to calculate visceral fat, and the VAI's accuracy in gauging visceral fat was not evaluated"。既已承认 VAI 未与内脏脂肪对照验证，"sensitive indicator"这一判断就缺少本文证据。

### 数据、材料与伦理披露

数据可得性写得规范：给出 Dryad 的 DOI（10.5061/dryad.8q0p192），并说明该库允许在其它科学假设下使用，这一点值得肯定，也意味着任何读者可以复现。缺的是分析代码与变量衍生规则（VAI 的计算是否按原文公式、单位是否换算）。伦理写"The studies involving human participants were reviewed and approved by the Institutional Review Board of the Murakami Memorial Hospital"，无批号、无日期；知情同意写"provided their written informed consent"，指原队列的同意。资助与利益冲突均为无。研究未注册，也未提及事先的统计分析计划。

### 无法核实（需补充材料）

- 参试者流程图与各阶段排除人数；
- 随访次数、间隔、末次随访日期；
- 失访与死亡的处理方式；
- 缺失数据比例与插补方法；
- 分析代码与 VAI 的衍生脚本；
- 伦理批号与日期；
- RCS 的节点设定与敏感性分析；
- 亚组交互作用的 P 值；
- Fig. 2 的风险人数表；
- Dryad 数据版本与下载日期；
- 是否有预注册的分析计划。

DeepSeek
