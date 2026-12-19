# 一例神经发育障碍患儿中 ZNF711 与 SRCAP 共现变异的全外显子组测序识别（*The Application of Clinical Genetics*，2026）
证据基础：全文（*The Application of Clinical Genetics*，2026;19:625023；DOI: 10.2147/TACG.S625023）

## 第三遍：写作、报告规范与可复现性

### 个案报告缺少 CARE 要求的骨架

全文依次为背景、方法、结果、讨论、结论，没有单独的局限性段落，也没有声明遵循 CARE（个案报告报告规范）。CARE 要求的时间轴、既往检查与治疗经过、诊断性评估的具体工具与评分、患者/家庭视角，在文中或缺失或只有一句。例如，"Chinese Developmental Scale"只给了结论"粗大运动与语言延迟"，没有给出各能区的分值；"moderate ID"没有说明依据哪个量表、由谁评估、是否重复评估；5 岁随访只写"能跳、无口语、能理解简单指令"，没有发育商或适应行为评分。对一个个案报告，这些细节不是装饰，它们决定了读者能否判断表型描述的可信度。

### 图注与正文的子图编号对不上

Figure 3 的图注写"Prediction of the effect of ZNF711 (A and B) and SRCAP (C and D) variants"，即 ZNF711 占 A、B 两个子图、SRCAP 占 C、D；正文却写"AlphaFold 3 revealed that the ZNF711 (p.E69*) variant disrupted the C2H2 domains… (Figure 3A)"与"AlphaFold 3 showed that SRCAP protein structure was changed (Figure 3B)"。按图注，3B 属于 ZNF711，按正文，3B 属于 SRCAP；两张图到底各含几个子图、红球标的是哪一个变异，读者无法确定。对一篇以"结构预测支持致病性"为论据的论文，图与文指向不一致，等于论据本身不可核查。

### 新颖性声明的范围前后漂移

摘要写"the first case of concurrent ZNF711 and SRCAP variants in China"，讨论写"this represents the first case of compound likely pathogenic variants in both genes"，没有"in China"的限定。前者是地域性声明，后者是全球性声明，两者的可证伪成本差得很远。讨论中引用的 Li 等（文献 14）已经报告过 SRCAP 与 SHANK3 共现的个案，说明"SRCAP 与其他 NDD 基因共现"并非首次，本文真正的新颖点只是"与 ZNF711 共现"。把一个更窄的声明写成更宽的声明，会让读者高估其文献价值。

### 方法学工具未给版本与出处

AlphaFold 3 与 PyMOL 在 Methods 中各出现一次，均无版本号、无引用、无参数（是否使用 MSA、是否启用模板、模型排名如何选择）；"multiple bioinformatics tools"预测有害性，却只报了 REVEL 一个分值，其余工具的名称与结果一概未给。BWA 0.6.2 与 GATK 3.4 虽给了版本，但未给具体命令与过滤参数，ANNOVAR 也未给数据库版本。若另一位分析者拿到同一份 fastq，无法复现"两个可能致病变异"的筛选过程。数据共享写得很到位——原始数据存于 GSA-Human（HRA017448），这在个案报告中并不常见，值得肯定——但共享的是数据，不是分析流程；而本文的核心恰恰是"如何从数据走到这两个变异"。

### 表格无法自洽

Table 2 按研究列出病例数与各表型计数，Table 3 按研究列出 DEHMBA 表型，两表都没有合计行，也没有在表注中说明"U"在计算时如何处理。正文的百分比（46 例中 ID 44 例、40 例中 ID 27 例）无法从表中逐列加总复算：Table 3 的 ID 行可见数字为 17、5、1、U、1、U、1、1，合计 26，与正文的 27 不一致。Table 3 的表头在每位作者名下重复"Proximal SRCAP"，其中 Nogueira 一列标为"Distal SRCAP"，但表注对 proximal/distal 的定义放在表末，读者读到列头时无从判断。对以"汇总既往病例"为重要论据的论文，表格不可复算意味着汇总本身不可核查。

### 命名、缩写与格式

变异命名使用 p.E69*，按 HGVS 推荐应写作 p.Glu69Ter；"Hemi""Het""M"等缩写在表内使用但未在表注统一说明；基因名斜体在正文与表中不一致。参考文献中，文献 34 是一篇 iPSC 资源论文，却在正文承担"该变异已被报道为 DEHMBA 病因"的临床论证（详见第二遍），这属于引用与论点不匹配，而非格式问题；但同一处把"novel"与"has been reported"并置，暴露的是成文时的逻辑核对缺失。伦理部分写得规范：批准号、知情同意、面部照片发表许可均有明确交代，这在涉及儿童面容的个案中值得肯定。

### 无法核实（需补充材料）

CARE 清单是否随投稿提交；发育评估量表名称、分值与时点；AlphaFold 3 与 PyMOL 的版本、参数与引用；REVEL 之外"multiple tools"的清单；Table 2/3 的完整计数与"U"的处理规则；两个变异是否已提交 ClinVar/LOVD；分析代码与过滤参数——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
