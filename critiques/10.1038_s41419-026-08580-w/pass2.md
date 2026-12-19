# 组蛋白乳酸化驱动的反馈环路调控嘧啶代谢促进口腔癌变（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:316；DOI: 10.1038/s41419-026-08580-w）

## 第二遍：证据强度与结论边界

### 位点富集被直接读成"位点特异的转录激活"

图 4F 的 IGV 轨道显示 H3K18la 信号落在 TK1 启动子区，图 4G 的 ChIP-qPCR 显示糖酵解抑制剂处理后该处富集下降；随后 TK1 的 mRNA 与蛋白同步下降（图 4H、I），作者据此写"H3K18la activates TK1 transcription"。缺的一环是：没有任何证据表明 TK1 的下降由该位点的乳酸化减少所致，而不是糖酵解被抑制后全局转录与细胞状态改变的结果。2-DG 与 oxamate 同时降低细胞活性（图 2D）、诱导 G0/G1 阻滞（图 2G）与凋亡（补充图 1D），TK1 本身又是 G1/S 期酶（作者在讨论中自述"increases during the G1/S transition"），细胞周期一变，TK1 必然下降。要把位点与基因连起来，至少需要一个只改变该位点的手段（启动子区 dCas9-p300 或位点定向去乳酸化），否则"富集"只是必要条件。

### 单向的"抑制—下降"被画成了正反馈环路

图 8 的环路是：XAV939（10 μM，24 h）抑制 β-catenin → c-Myc 与 LDHA 下降 → 乳酸与 H3K18la 下降 → TK1 下降。这条链全部由一次药物处理、单一浓度、单一时间点的蛋白印迹支撑（图 8B、C），没有任何一个环节做过时间分辨（谁先谁后）、没有剂量-反应、没有环路增益的定量（例如抑制任一位点后乳酸的回升幅度与周期）。任何一组双向相关的分子都可以被画成这样的环；要称为"positive feedback loop"，需要展示扰动后的振荡、阈值或滞后行为，而本文只有一条单向通路加一次药物阻断。

### 摘要说"阻断癌前病变形成"，设计与这句话相差 17 周

摘要写"Glycolysis inhibitors blocked the formation of precancerous lesions and OSCC in the 4NQO-induced tongue carcinogenesis model"，图 3A 的方案是 4NQO 饮水 16 周、第 17 周才开始给 2-DG 或 oxamate、第 20 周结束。给药开始时病变已经形成（图 3D 的病理分级正是用于此时点的分类），因此实验测的是"已形成病变在 3 周干预下的进展"，不是"形成是否被阻断"。若要把结论写成预防，干预必须与致癌物同步开始；若维持现有设计，措辞应改为"抑制已形成病变的进展"。

### HPV 阴性亚型的结论建立在一株细胞系的一次阴性结果上

图 10 显示 UPCI-SCC-154 在 2-DG 4 mM 或 oxamate 20 mM 下 Pan-Kla 与 H3K18la 下降（10A），但活力与克隆形成"did not significantly inhibit"（10B–D），作者由此推论 HPV 阳性 OSCC 对该节点的依赖更弱，并在讨论中扩展为"etiological heterogeneity"。这里只有一株细胞、每个条件三次重复，没有等效性界值，也没有第二株 HPV 阳性系（如 SCC-090、UD-SCC-2）复现；"未达显著"在 n=3 下既可能是真阴性，也可能是检验效能不足。以此支撑一个亚型层面的机制差异，证据层级不够。

### 乳酸是底物还是信号分子，本文无法区分

作者在局限性中承认"the link between intracellular lactate derived from glycolysis and histone lactylation is not directly demonstrated. The isotope tracing experiment needs to be carried out"。这一自陈很诚实，但它动摇的不只是一处细节：全文的因果骨架是"糖酵解↑→乳酸↑→H3K18la↑→TK1↑"，而乳酸同时是能量底物、pH 调节者、GPR81 配体与糖异生原料。用 LDHA 敲低加 NaLa 回补只能说明外源乳酸能恢复表型，不能说明内源乳酸经乳酸化起作用；抑制 2-DG 与 oxamate 又同时改变了细胞周期与凋亡。缺 13C-乳酸示踪与"乳酸化缺陷但乳酸水平正常"的模型，这条骨架的每一步都还是并列的相关。

### p53 的横断面关联被写成机制上的"一致"

表 1 把 30 例 OSCC 按 H3K18la 的 SI 中位数（8.5）分成高、低各 15 例，与 p53 IHC 阳性/阴性做 Fisher 精确检验，得 14/16 对 1/14，P < 0.001。这是一个截面相关：p53 失活可提高乳酸生成（作者引文献 59 支持），高乳酸也可能反过来选择 p53 突变克隆，方向无法从这张表判断。文中没有 p53 测序、没有 p53 与 TK1 的直接实验、也没有把 p53 状态作为分层变量重算 H3K18la 与预后的关系，却在讨论中写"which was consistent with our hypothesis"。

### 结论边界

可以保留：OLK 与 OSCC 组织的乳酸含量与 Pan-Kla/H3K18la 染色强度高于正常黏膜；DOK 与 CAL27 细胞中 2-DG、oxamate 或 LDHA 敲低可降低乳酸与 H3K18la 并抑制增殖、克隆形成与迁移侵袭；4NQO 模型第 17–20 周给予 2-DG 或 oxamate 可减小舌部病变面积并降低病变分级；TK1 在 OSCC 中高表达、敲低后增殖与克隆形成下降；oxamate 对 DOK/CAL27 的抑制作用可被 TK1 过表达部分逆转。必须降级：H3K18la 对 TK1 的位点特异性转录调控；糖酵解/H3K18la/TK1/β-catenin 构成正反馈环路；糖酵解抑制剂"阻断"癌变形成；以及 HPV 阳性与阴性 OSCC 在乳酸化依赖上的分野。

### 无法核实（需补充材料）

- 是否有 TK1 启动子报告基因或位点定向干预实验（若在补充材料，需给图号）；
- XAV939 处理的时间分辨数据与剂量-反应；
- 4NQO 组在给药前的病理分级，用以证明"已形成病变"的基线；
- 第二株 HPV 阳性细胞系的结果；
- 13C-乳酸或 13C-葡萄糖示踪；
- 乳酸化被抑制时 H3K18ac 是否保持不变；
- p53 的测序结果与 p53 分层后的生存分析；
- 乳酸化水平与乳酸含量在个体层面的配对相关；
- 正常黏膜的取材部位与是否邻近癌组织；
- 各细胞系的来源鉴定记录。

DeepSeek
