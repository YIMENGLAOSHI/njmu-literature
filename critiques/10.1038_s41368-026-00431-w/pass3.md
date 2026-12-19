## 第三遍：写作、报告规范与可复现性

### 抗体清单缺 RRID、克隆号与适用性验证

O-GlcNAc 用 Abcam ab2739（IB 1:1000，IHC/IF 1:50），OGT 用 Proteintech 11576-2-AP，MEIS2 在 IB 用 HUABIO ET7107-04、在 IF/IHC 换成 Santa Cruz sc-515470，两个克隆的结果被当作同一指标使用。全文没有 RRID、没有批号、没有敲低或敲除样本上的条带特异性验证。O-GlcNAc 是泛修饰，ab2739 的信号强度对裂解液配制、封闭剂与糖基化程度极其敏感，而图注未标出任何阳性对照（如 TMG 处理裂解物）作为批间可比性的锚点。

### 图注撑不起独立阅读

图 1 只写染色方法与比例尺，没有 n、没有分组数、没有统计；图 3 的图注完全没有样本量与检验方法，正文却对腭裂率给出"far above that in the control group"的定性判断；图 6 图注写 n=3 biologically independent experiments，但 c、d 涉及两种细胞、两种药物处理共四组，读者无法知道每组 n；图 10 图注把 b 的 n=3 与 d 的 n=10 并列而不解释单位差异。按 Nature 系列图注自洽要求，误差棒定义、检验名称与 n 必须在图注内闭合，此处均未做到。

### 术语拼写错误已影响机制表述

正文把 morpholinos 写成"morpholines"、homeobox 写成"homing box"、homeodomain 写成"homeothorax"、stem cells 在 Scheme 1 写成"stell cells"，另有"O-GlcNAylation"多处出现。这些不只是排版问题：MEIS2 属 TALE 家族同源域蛋白，结构域名称错位会让读者误判其 DNA 结合与蛋白互作机制；morpholino 拼写错误则直接影响方法学检索与试剂溯源。

### 关键质粒只给序列表，未存放公共库

补充表 1、2、3 分别列引物、shRNA 靶序列与 qPCR 引物，但 pcDNA3.1-HA-MEIS2、pcDNA3.1-3xFlag-OGT、MEIS2-S237A、pGL1-SHOX2 启动子报告载体、pXT7-meis2-S238A 均无目录号、无存放库（Addgene 等），文中甚至没有"available upon request"式说明。MEIS2-S237A 与 S238A 是本研究的核心工具，其他实验室无法复现这两个构建体的做法（overlapping PCR 的具体策略亦未写出）。

### 数据可得性声明整体缺失

全文只有"Supplementary information"一句，没有 data availability 小节，没有原始免疫印迹全膜图、没有 ImageJ 定量脚本、没有 qPCR 原始 Ct 值。图 7e–g 的半衰期曲线只给拟合后的散点，未给原始条带灰度、拟合方程与 R²。以蛋白稳定性为核心论据的论文，原始膜图与灰度表是判断"半衰期差异是否成立"的必需品，缺此一项，S237A 更不稳定的结论只能按作者陈述接受。

### 伦理编号书写不清，覆盖范围无法核对

伦理段写"(IACUC-2503069 and IACUC-2303019 for zebrafish and mice, respectively)"，括号不配对，两个编号分别对应斑马鱼与小鼠；小鼠实验跨 E10.5–E16.5 多个批次、历时可能超出单个 protocol 有效期，文中未说明是否续期。孕鼠纳入标准（8–12 周、20–25 g）与合笼比例 3:1 有写，但每组孕鼠只数、窝数、吸收胎计数缺失；斑马鱼一侧未说明麻醉与安乐死以外的饲养密度与胚胎筛选标准。

### ARRIVE 2.0 条目大面积缺席

可核对的只有"pregnant mice at E10.5 were randomly divided into groups"一句，缺分配方法（随机数表/抽签）、分配隐藏、组织学与 IHC 定量的盲读安排、样本量依据、排除标准（流产、吸收胎、严重畸形）、人道终点、每只母鼠贡献的胚胎数。斑马鱼实验同样缺注射批次、存活率与 MO 畸形率，而畸形率本身是解释腭部表型的关键混杂变量，报告规范要求单列。

### 数据、材料与伦理披露

细胞系披露较完整：HEPM（ATCC CRL-1486）与 HEK293（CRL-11268）给出 STR 鉴定与支原体阴性，这是本批次中少见的达标项。试剂多给货号（Macklin 1349705-7、Aladdin 8001-30-7、MCE HY-119738、Vector AL-1023S），可追溯性尚可。短板集中在三处：无 data availability 声明；核心质粒与 shRNA 构建体不共享；影像原始文件（IHC/IF 全片、Western 全膜）未提供。资助信息（NSFC 82201002、82501088，中国博士后 2024M751493）与利益冲突声明齐备，未见企业参与，这一点不构成偏倚来源。

### 无法核实（需补充材料）

- 各抗体的 RRID、批号与在敲低样本上的验证图；
- 图 1、图 3 的样本量与统计检验；
- 图 6c、6d 每组的独立实验次数；
- 半衰期拟合的原始灰度、方程与 R²；
- qPCR 的引物效率与原始 Ct；
- IHC/IF 全片扫描文件与定量阈值；
- 质粒图谱与构建策略（overlapping PCR 的引物设计）；
- 小鼠实验的 IACUC 批准有效期与是否覆盖全部批次；
- 斑马鱼注射批次、存活率与畸形率；
- 是否向公共库提交任何构建体或测序数据；
- 图 9 中 shOGT 稳转系的敲低效率复核；
- TMG 与 OSMI-1 的批号与配制溶剂（DMSO 终浓度未给）。

DeepSeek
