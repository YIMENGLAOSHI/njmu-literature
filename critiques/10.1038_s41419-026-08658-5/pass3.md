# KAT5 介导的乙酰化增强 OTUB2 对 HASPIN 的去泛素化并促进乳腺癌进展（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:411；DOI: 10.1038/s41419-026-08658-5）

## 第三遍：写作、报告规范与可复现性

### 三处图注的蛋白名与面板内容对不上

图 7I 的图注写"Model showing that OTUD2 promotes HASPIN deubiquitination and promotes BC progression"，全文其余位置一律写作 OTUB2，OTUD2 是另一个去泛素化酶（YOD1），这一处既可读成笔误，也可读成引用了错误的分子。图 6N/O 的图注写"transfected with Myc-HASPIN, His-Ub, HA-OTUB2, and HA-OTUB2"，同一个质粒列了两遍，而正文说明该组应包含 Flag-KAT5；读者无法确认 N/O 两个面板里到底转了什么。图 4G/H 与图 5D/E 的图注写"MCF cells"，本文使用的细胞系是 MCF7。三处都出现在图注——即读者据以理解面板的唯一入口。

### 免疫组化的方法与所用显微镜不匹配

IHC 段写"we stained the samples with dimethylbenzene and hematoxylin"——二甲苯是透明剂，不是染色剂，此句字面意思成了"用二甲苯与苏木素染色"；同一段末尾又写"scanned the tissues under ﬂuorescent microscope"，而前面的流程是 DAB 显色加苏木素复染的明场显色体系。若确实用荧光扫描仪采集明场切片，需说明是明场模式还是荧光通道；若用的是 DAB，则"荧光显微镜"是错误描述。评分规则"multiplying the intensity and percentage scores"也没有给两级评分的具体分档，两位观察者的一致性同样未报。

### 伦理批号的时间与样本采集期不合

"Patients and materials"写样本收集于"June 2019 to December 2020"，而伦理批号为"KY-2024-299-01"，编号与年份均指向 2024 年；动物实验批号为"DW-P-2024-029-01"。若这两个批号是补批或回顾性审批，应明确说明并交代当时样本采集所依据的审批；若批号年份只是编号规则，也应给出原始批准日期。此外，130 例组织芯片购自"Shanghai Xinchao Biotechnology"，商品化芯片通常附带供者知情同意声明，本文未说明该芯片的伦理来源与是否可追溯，而图 7F/G 的生存分析完全建立在这批样本上。

### 数据可得性只有一句话，质谱原始文件没有去处

DATA AVAILABILITY 全文为"The data of LC-MS/MS are provided in the paper and its Supplementary Information"。IP-MS 的原始谱图（RAW）与搜索结果（proteinGroups/peptides 表）无法放进补充材料，规范做法是存入 ProteomeXchange/PRIDE 并给 PXD 编号。图 1G 只展示了一张考马斯亮蓝胶与一条 OTUB2 条带，没有肽段数、覆盖度、打分，也没有说明除 OTUB2 之外还鉴定到哪些 DUB——而这恰是"OTUB2 是 HASPIN 的结合伙伴"这一发现的唯一来源，且只有一次实验、无重复、无定量。

### 局限性的编号在同一段里断掉

讨论的局限性段以"Firstly"开头，第二点改用"In addition"，第三点写"Thirdly"，第四点写"Last"。四处并列却只有三个序数词，读者在引用"作者自述的第二条局限"时无从对应。同一段的第二点写得相当长（转录调控、其他 DUB 代偿、翻译效率、蛋白固有稳定性、细胞系背景差异五个可能），把一段自我限定写成了五种可能性的罗列，反而模糊了作者认为最可能的那一个。

### 语言问题影响了关键句的可读性

结果段有"we wondered the underlying mechanism in which HASPIN was upregulated"，"in which"在此不成立；"To sum up, our results suggested that OTUB2 contributed to HASPIN protein degradation and stabilization"一句里"降解"与"稳定"并列，与全段结论（OTUB2 抑制降解、促进稳定）相反，属于会改变语义的笔误。摘要"OTUB2 overexpression-induced HASPIN upregulation drives BC cell proliferation and invasion both in vivo and in vitro"中，in vivo 部分全部在裸鼠完成，缺少免疫系统，"BC progression"的表述需要限定。类似的口语化表达（"meticulous detection"、"elaborately revealed"）在结果段多次出现，与实验描述所需的克制语气不符。

### 材料与方法的可复现性有明显亮点

细胞系来源与鉴定写得比同类论文规范：三株乳腺癌细胞与 HEK-293T 均注明来自中国科学院细胞库、经 STR 鉴定，并每 3 个月用 PCR 法做支原体检测；载体构建（pcDNA3.1-HA/Myc、pLVX-Puro、pGEX-6P-1、GV248）、Ub 突变体清单（K6、K11、K27、K29、K33、K48、K63、K48R）、去泛素化缓冲液配方（50 mM Tris-HCl pH 7.4、1 mM DTT、1 mM MgCl₂、37 ℃ 2 h）与 MG132 用法（10 μM、6 h）都足以照做；抗体的完整信息虽放在补充表 S2，但至少存在。缺口在于：CHX、TSA、NAM、NU-9056 的浓度与时间未给，质谱数据无登录号，组织芯片的伦理来源与判读一致性缺失，动物实验只有一句"randomly assigned"。

### 无法核实（需补充材料）

- 伦理批号 KY-2024-299-01 的批准日期与所覆盖的采集期；
- 组织芯片供者的知情同意与伦理来源；
- IP-MS 的 PRIDE 编号、重复数与除 OTUB2 外的候选蛋白；
- CHX、TSA、NAM、NU-9056 的工作浓度与处理时长；
- IHC 的实际成像方式（明场或荧光）与评分分档；
- 两位观察者对 HASPIN、OTUB2 评分的一致性；
- 图 6N/O 的正确转染组合；
- 图 4G/H 与 5D/E 所用细胞系（MCF7 还是其他）；
- 动物实验的人道终点与肿瘤体积上限；
- 抗体表 S2 中是否含所有一抗的克隆号与稀释度；
- 讨论局限性段第二条的具体内容。

DeepSeek
