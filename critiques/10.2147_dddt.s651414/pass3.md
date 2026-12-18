# 老年患者同次双向内镜检查中丙泊酚或环泊酚镇静辅用奥赛利定的多中心随机 2×2 析因试验｜Drug Design, Development and Therapy，2026

证据基础：全文

## 第三遍：写作、报告规范与可复现性

### 一、报告规范的达成度较高

试验按 CONSORT 2025 与析因试验扩展报告，补充材料含两份清单；2025 年 10 月 23 日在中国临床试验注册中心前瞻注册（ChiCTR2500110992），早于入组；方案版本 1.4、伦理批号（2025-SR-216）齐备；明确声明主要终点在试验启动后未改变，并区分预设分析与 post hoc 分析；附生成式 AI 使用声明（仅用于语言润色）。这一套在同类镇静类 RCT 中属上游水平，值得作为模板。

### 二、关键的分析层材料仍不可得

数据可得性写 "deidentified data ... available from the corresponding authors upon reasonable request"。对一篇前瞻注册的 RCT，这不符合当前 ICMJE 对试验数据共享的期待：应至少给出个体数据、数据字典与分析代码的获取路径或时间表。统计软件只写 "IBM SPSS Statistics version 29.0 and R version 4.3.3"，未给包名与版本——本文大量使用析因线性模型的估计边际均值与 HC3 稳健标准误，这必然涉及 emmeans、sandwich 一类包，缺包版本则估计边际均值的加权方式与区间算法不可复现。方案与统计分析计划未公开，仅以"Appendix S1 提供英文版方案描述"带过。

### 三、表格呈现存在列错位

Table 3 中 "Anesthesiologist satisfaction" 一行在本刊 PDF 里给出 6 个组内数值对应 4 个随机组，随后 "Participant satisfaction" 行的组内均值（9.47、9.43）与效应估计（0.18，−0.03 至 0.38）也无法与四个臂一一对应。至少从版面看，列标题与数据行未对齐，读者无法确认哪个数值属于哪一组。Table 2 的 "P for interaction" 列在同一单元格并列两个数值（0.023 与 0.440），也需靠脚注推断归属。这类问题在排版层面可避免，却直接影响可核查性。

### 四、术语与冗余

"time to awakening" 与 "emergence" 在正文中交替出现，而英文麻醉学文献中 emergence 通常指停药至清醒，与本文"自初始给药起算"的定义不同，易生歧义；建议全文统一为 "time to awakening (from completion of the initial dose)"。"Sedation success" 允许 15 分钟内最多 5 次追加，因此 100% 的成功率几无区分度，正文与 Table 3 仍将其作为阳性次要终点列出，应说明其天花板效应。Discussion 反复以 "may partly reflect reduced supplemental sedative exposure" 自我修正，这一诚实值得肯定，但同一句在摘要、结果、讨论、结论出现四次，属冗余。

### 五、利益冲突的交代

试验药物经 "institutional procurement" 获得，未说明厂方是否供药、是否参与设计或审阅；资助来自吴阶平医学基金会，声明"资助方无角色"。奥赛利定在国内为单一厂家品种，读者会关心这一点。现有声明"作者无利益冲突"形式上合规，但缺少"厂方未提供药物、未参与研究"的明示，属可补强之处。此外未报告受试者对分组的猜测，也无成本或工作流层面的评价，而后者恰是"缩短 1.6 分钟离院准备时间"是否值得的判定依据。

DeepSeek
