# 超加工食品暴露与分类学推断的短链脂肪酸相关肠道菌群模式：一项探索性多数据集分析（*Frontiers in Nutrition*，2026）
证据基础：全文（*Frontiers in Nutrition*，2026;13:1931145；DOI: 10.3389/fnut.2026.1931145）

## 第三遍：写作、报告规范与可复现性

### 局限性段落有一处编辑事故

Discussion 的第八条局限出现句法断裂："…rather than participant-level replication of diet–microbiome associations remained susceptible to unmeasured clinical confounding. Sixth, the…"——句子在 associations 处被截断，作为第四点的收尾与第五点的起点都读不通，"Fifth"整条丢失。同段还出现 "I-I-MEDAS: Israeli Mediterranean Diet Adherence Screener" 的重复错排；结果部分写 "aHEI, hPDI, DASH, EAT-Lancet, and I-I-MEDAS"，括注重复叠加。这类痕迹通常说明修订后的清样未逐句复核。

### 指标量纲与术语在同一篇里漂移

"NOVA pct" 贯穿全文却从未定义量纲：只说是源变量 NOVA_pct 的沿用。读者无法知道 β 解释为"每增加 1% 能量占比"还是"每增加 1 个标准差"，这直接影响对 0.34 与 0.02 这类系数大小的理解。"SCFAs" 与 "SCFAs or related organic acids" 在代谢物部分被合并使用，而 10 种被测物里含乳酸、琥珀酸、异己酸，严格意义上只有乙酸、丙酸、丁酸、戊酸、己酸属短链脂肪酸；概念在标题层与测定层并非同一集合。

### 图注比正文更谨慎，二者口径不齐

图注写得相当克制：Figure 2 注明 "Sample size here denotes taxon features, not people"；Figure 3b 注明标记大小不编码功能置信度；Figure 7 注明 "do not validate an UPF-to-metabolite mechanism"。但 Results 的小标题仍是肯定句式，如 "UPF and healthy-diet scores show opposing microbial association profiles"、"NOVA pct is associated with a bidirectional species-level microbiome signature"。图注的限定没有回流到小标题，读者先读到的是断言。

### 回顾性队列缺 STROBE 的关键条目

IBD 问卷队列未提供参与者流程图，未报告筛查人数、排除人数、214 个条目的逐项缺失比例，也未说明 "unclear" 应答在 "known responses" 中占多大比重——而校正不耐受率的分母正是后者。STROBE 第 12c（缺失数据）、13（参与者流程）、14（描述性资料）、19（局限性陈述与偏倚方向）均不完整。相比之下，粪便队列把测序平台、软件版本（fastp 0.23.2、Kraken2 2.1.2、Bracken 2.7）与质控阈值（CV > 15% 剔除）写得清楚。

### 可复现性在代码与版本层面高于同类平均

作者给出 HPP 源文献 DOI、AGP 的 Qiita 10317 与 ENA PRJEB11419、DiMB-RE 的具体 commit（03012c98）与目录路径，并声明 Supplementary Code 含输入校验和与执行说明。这在数据再利用类论文里属上乘。缺口是：本地两队列原始数据受限（理由正当）、评分细则只在 Supplementary Methods 内、以及正文未给出补充材料与主文数字的对照索引。生成式 AI 声明写明用 GPT-6 做语言润色，符合期刊现行要求。

### 篇幅与信息密度

全文 11 页正文配 7 幅主图、10 张补充表，图件密度偏高：Figure 4 内含三个面板分别对应一致性、文献关系与模型比较，Figure 7 内含四个面板。每幅图都承担了独立论断，却没有一处正文完整列出 398 个显著 taxon 的名单，读者要核验任何一个方向判断都必须跳到补充表。对一篇以"探索性"自我定位的文章，把关键清单全部外置会削弱可核查性。

### 无法核实（需补充材料）

Supplementary Tables S1–S10 与正文数字是否逐项自洽；被删去的"第五点"局限原文；214 个食物条目的清单与编码规则；伦理批号 KY-2026-029-01 是否同时覆盖问卷队列与粪便队列；两个本地队列的收样时间窗是否重叠；HPP 表的下载日期与版本；参考文献 9、15、32 的卷期页码是否与原文一致。

DeepSeek
