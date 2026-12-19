# OGT 介导 MEIS2 的 O-GlcNAc 修饰并影响腭骨成骨发育（*International Journal of Oral Science*，2026）
证据基础：全文（*International Journal of Oral Science*，2026;18:32；DOI: 10.1038/s41368-026-00431-w）

## 第一遍：研究方法与统计

### atRA 模型只提供起点，功能检验整体外包给斑马鱼

小鼠部分只有 atRA 诱导模型（E10.5 灌胃 100 mg/kg，玉米油对照）与 HEPM 细胞的 shRNA 敲低，没有 OGT 或 Meis2 的条件性敲除小鼠。图 2a 的 Western 仅以 GAPDH 归一、n=3，图 2c、2d 的 IHC 为半定量；图 1a、1b 的 Von Kossa 与 Masson 只作定性展示，腭骨面积与矿化面积均无量化值。因此"OGT 影响腭骨化"在小鼠体内只到表达相关这一步，真正的功能缺失由 2 ng/μL 的 ogt MO 与 16 μmol/L 的 OSMI-1 在斑马鱼中承担，而这两个工具都不具备基因特异性。两类证据在结果段并列陈述，容易被读成小鼠遗传学结论。

### 翻译阻断型 MO 的效率用 RT-qPCR 确认，验证手段与试剂机制相反

方法给出 ogt MO 为 5′-CCACGTTCCCCACCGAGCTTGCCAT-3′，属翻译阻断型；这类试剂不降解转录本，mRNA 水平本不应下降。文中却写"the efficiency of ogt-knockdown and OSMI-1 inhibition of O-GlcNAc via RT-qPCR was confirmed (Figure S2A)"。RT-qPCR 既不能证明 OGT 蛋白减少，更不能证明 O-GlcNAc 修饰下降（后者需 Western 或 sWGA）。文中也没有 OGT 抗体在斑马鱼胚胎中的适用性验证，没有 MO 的 p53 类脱靶评估，而结果段确实记录了体轴缩短、头部变小等普遍毒性表型，这些表型与"腭骨化缺陷"在形态上难以分离。

### 对照 MO 序列中间多出一个连字符，且全篇只有一个注射剂量

标准对照 MO 写作 5′-CTAAAAGCA-GCAGGAGGCGATTCAT-3′，序列中段出现连字符，无法判断真实碱基组成与长度；也未说明它与 ogt MO 是否等长、是否五点错配、是否做过基因组唯一性比对。实验只用一个 MO 剂量（2 ng/μL）与一个 rescue 剂量（ogt mRNA 50 pg/胚胎），没有剂量-反应曲线，无法排除注射损伤或试剂过量造成的表型。OSMI-1 用 16 μmol/L 持续处理，同样没有 8、16、32 μmol/L 的梯度，也没有测 IC50 或整体 O-GlcNAc 抑制率的定量。

### shRNA 稳转系的筛选浓度写成 2 mg/mL

"Cells expressing the constructs stably were chosen with puromycin (2 mg/mL) for seven days"。嘌呤霉素的常规工作浓度在 μg/mL 量级，2 mg/mL 高约三个数量级，哺乳动物细胞在此浓度下通常数日内即全部死亡。这要么是单位笔误，要么说明筛选条件失控；无论哪一种，图 4、7、8、9 中 shOGT 与 shMEIS2 稳转系的构建过程都无法照做。补充表 2 只列靶序列，没有给出敲低效率的定量（mRNA 与蛋白各下降多少），也没有说明所用 shRNA 是否带抗性标记以便做回补。

### 误差棒的含义在方法与图注之间互相矛盾

方法写"Data were indicated by mean ± standard error of the mean (SEM)"，图 2、4、5、6、7、8、9 的图注却一律写"mean ± SD"。同一篇论文的误差棒表示不同的离散度，读者无法据图判断组内变异。方法还写"Dunnett's multiple comparisons test or Turkey's multiple comparisons test"，图注只写 Tukey's，选择规则（何时用 Dunnett、何时用 Tukey）没有交代，Turkey 本身是拼写错误。所有图注统一 n=3 biologically independent experiments，但未说明三次是否为不同批次的 HEPM、不同传代代数或不同供体，也没有样本量依据。

### 两个关键时间点在正文与方法中给出不同数值

正文写 MEIS2 敲低后"reduced ALP activity on the 5th day of induction and fewer calcium nodules on the 14th day"；方法写 ALP 检测是"After 7-days incubation with conditional medium"。5 天与 7 天不能同时成立，而 ALP 活性随诱导天数上升，读数日不同会直接改变组间差值。斑马鱼一侧同样错位：结果段与图 3b、图 10c 的骨矿化分析在 9 dpf 进行，方法却写"Bone mineralization levels were evaluated by staining 120 hpf zebrafish larvae with Alizarin Red"（120 hpf 即 5 dpf）。骨化缺陷出现在哪个阶段因此无法确定。

### 分析单位在"实验批次"与"胚胎/鱼"之间来回切换

图 10b 的腭裂率标"n = 3 biologically independent experiments"，图 10d 的蝶前骨矿化 IOD 标"n = 10"，前者以批次为单位、后者以个体为单位，两者并列呈现却不说明每批胚胎数、如何合并、是否做了嵌套处理。全文没有一处交代腭裂判定的盲法与判读者人数，而"ethmoid palate 中线细胞缺失"这一标准依赖主观判读。方法称胚胎"collected at random"，但随机化的实施方式与每组最终计数均未给出。

### 无法核实（需补充材料）

- ogt MO 的实际长度、错配设计与其对 OGT 蛋白的敲低效率（Western 或 O-GlcNAc 染色）；
- 对照 MO 序列中连字符对应的真实碱基，是否做过基因组唯一性比对；
- OSMI-1 浓度选择依据与整体 O-GlcNAc 抑制率的定量；
- 嘌呤霉素筛选的真实浓度与 shRNA 敲低效率的定量；
- 各图 n=3 是否为不同细胞批次的生物学重复，HEPM 的传代范围与供体信息；
- 图 2 与图 4–9 误差棒究竟为 SD 还是 SEM，是否有原始灰度数据；
- ALP 读数日（5 天或 7 天）与斑马鱼骨染色时间点（9 dpf 或 120 hpf）的真实设置；
- 每组孕鼠只数、窝数、吸收胎与畸形胎的计数及排除标准；
- 斑马鱼每组的胚胎总数、注射批次、存活率与畸形率；
- 腭裂与骨矿化判定的盲法安排与判读者一致性；
- IHC 与免疫荧光的定量方法（阳性面积比、阈值设定、每只动物切片数）；
- 是否有 OGT 或 Meis2 条件性敲除小鼠数据未发表或未纳入。

DeepSeek
