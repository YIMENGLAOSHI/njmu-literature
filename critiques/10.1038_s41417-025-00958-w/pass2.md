## 第二遍：证据强度与结论边界

### Mcl1 在宫颈癌高表达的证据链里，引用的两篇文献是 CCLE 而非 TCGA

结果段写"Mcl1 expression in cervical cancer ... derived from TCGA DataSet [48, 49]"，而参考文献 48 是 Ghandi 等 2019 年 *Nature* 的细胞系百科（CCLE）论文，49 是 CCLE 与 GDSC 的药物基因组一致性论文，两者都不是 TCGA 宫颈癌队列。图 1A 的横轴是"cervical cancer vs. non-cervical cancer"，但 TCGA-CESC 中正常宫颈样本仅个位数，无法支撑这一比较。图 1B 的生存分析没有给截断值的选择方法、没有 HR 与 95% CI、没有对分期、年龄、治疗方式做多因素校正，也没有风险人数表。以此作为"靶点合理性"的第一块砖，砖本身是松的。

### 组织与流式的人样本对照定义松散，样本量未报

图 1C、1D 的"non-cervical cancer"被定义为"cervix from women underwent total hysterectomy without cervical cancer"，即因良性疾病切除的宫颈，属可接受的对照，但病例数与配对条件（年龄、绝经状态、HPV 状态）均未给出。图 1F、1G 用流式测组织中的 Mcl1 阳性细胞比例，方法段没有写组织如何解离成单细胞、是否固定破膜、门控策略与同型对照；MCL1 是胞内蛋白，未破膜则信号不可解释。抗体只在免疫荧光段出现（anti-MCL1，1:200，ab32087），流式用的是哪一支抗体、哪个克隆，全文未交代。

### 体内抑瘤效应可能来自 EV 本身的负荷，而非编辑

图 5 显示 EVsRNP(Cas9-sgMcl1) 组的肿瘤生长与瘤重低于 PBS 与 EVsRNP(Cas9-sgGFP) 组，图 5E 的 IHC 显示 Mcl1 蛋白下降。三个问题：其一，每只小鼠累计 6×10^11 颗粒的静脉注射本身会带来网状内皮系统负荷与肝脾应激，而 PBS 对照没有等量空载 EV；其二，Mcl1 蛋白下降只在 IHC 层面呈现，没有 Western 定量、没有给药后不同时间点的检测；其三，未检测肿瘤内凋亡（TUNEL、cleaved caspase-3），"通过诱导凋亡"这一机制在体内没有直接证据，只有体外的 Annexin V 数据。作者自己把疗效描述为"moderate antitumor activity"，与摘要"remarkable antitumor effects"不同级。

### 脱靶评估缺位，而"正常器官无 indel"是低灵敏度检测下的阴性

图 7B 报告肝、肾、PBMC、骨髓细胞中未检出 indel，图 7E 报告未活化与预活化 T 细胞中未检出 indel，讨论据此称"genome editing was predominantly confined to the target tumor cells"。这些结论建立在单一靶位点的 Sanger 测序上，没有全基因组水平的脱靶检测（GUIDE-seq、CIRCLE-seq、DISCOVER-seq 或 WGS），也没有对 sgMcl1 做任何生信脱靶预测与候选位点验证。作者在讨论中承认"we did not directly assess off-target effects"，但同一段的"specificity"表述与之矛盾。对基因编辑疗法，"未检出"与"不存在"之间的差距需要检测灵敏度来界定，而本文没有给。

### 用 Ki67 与 T 细胞解释肿瘤选择性，是概念滑移

图 7C–E 比较未活化 T 细胞、预活化 T 细胞与 HeLa 的 Ki67 比例，并以"肿瘤细胞复制快、染色质解聚、NHEJ 活跃"解释编辑的肿瘤偏好。这一论证有两处滑移：HeLa 与 T 细胞在 EV 摄取能力、内吞途径与胞内运输上完全不同，编辑差异可来自摄取而非细胞周期；而体内实验用的是裸鼠，T 细胞本就缺失，人体内的正常增殖组织（肠上皮、骨髓）并未被纳入这一比较。把"体外三种细胞的相关"当作"体内肿瘤选择性"的机制，属于跨越了两个层级的推断。

### 靶向递送在疗效层面完全没有被检验

标题与摘要都强调 targeting，但抗 HER2 模块只出现在图 6 的体外摄取实验，且"Her2+ HeLa"的构建未描述；体内治疗（图 5）与生物分布（图 7）用的都是未修饰 EV。因此本文能支持的表述是"未修饰的工程化 EV 可在一定程度上把 Cas9 RNP 送入肿瘤并产生 on-target 编辑"，不能支持"向宫颈癌靶向递送"。生物分布一侧，图 7A 显示肝 50% 细胞 GFP 阳性、肿瘤 40%、肾与 PBMC 也有信号，说明大部分载体被肝摄取——这恰是靶向性不足的证据，却未被作为问题讨论。

### 缺 Mcl1 通路的功能闭环

即便编辑成立，从"Mcl1 被敲除"到"肿瘤缩小"之间还应有一环：Mcl1 缺失是否引起肿瘤细胞凋亡、是否被其他抗凋亡蛋白（Bcl-2、Bcl-xL）代偿。本文没有 sgRNA 抗性 Mcl1 的回补实验，没有与 MCL1 小分子抑制剂（如 S63845）的平行比较，也没有检测 Bcl-2 家族其他成员在编辑后的变化。若肿瘤在编辑后上调 Bcl-xL，抑瘤效应会被低估，而"靶向 Mcl1"的合理性也会被削弱；这些在讨论中均未涉及。

### 结论边界

可以保留：HEK293T 经 Lamp2b-PhoCl 质粒可把 Cas9 分选进 EV 沉淀（图 2C 的 Western）；这些 EV 能被 HeLa 摄取并递送 GFP/nanoLuc 货物（图 3）；EVsRNP(Cas9-sgMcl1) 在体外降低 HeLa 的 Mcl1 蛋白、抑制迁移与活力、增加凋亡（图 4）；在裸鼠皮下瘤中抑瘤幅度"moderate"（图 5）。必须降级：靶向递送（抗 HER2 未进入体内）、“有效递送”的效率主张（无载量与编辑效率定量）、体内凋亡机制、脱靶安全性，以及任何指向临床转化的表述。

### 无法核实（需补充材料）

- 图 1A 所用 TCGA 队列的样本构成（肿瘤与正常各多少例）；
- 图 1B 生存分析的截断值、HR 与多因素模型；
- 人组织标本的例数、配对条件与伦理来源；
- 流式检测 MCL1 的抗体克隆、破膜方案与门控；
- 体内实验的空载 EV 等量对照；
- 肿瘤组织的 Mcl1 Western 定量与时间点；
- 体内凋亡指标（TUNEL、cleaved caspase-3）；
- sgMcl1 的脱靶预测与候选位点验证；
- 肝 50% GFP 阳性却无 indel 的解释；
- sgRNA 抗性 Mcl1 回补或 MCL1 抑制剂平行比较；
- Bcl-2/Bcl-xL 在编辑后的表达变化；
- "Her2+ HeLa"的构建与 HER2 表达验证。

DeepSeek
