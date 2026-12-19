# 运动经 POU2F2–SPOCD1–PI3K/AKT 轴抑制肺腺癌细胞增殖并诱导凋亡（*Clinical and Translational Oncology*，2026）
证据基础：全文（*Clinical and Translational Oncology*，2026;28:3774–3789；DOI: 10.1007/s12094-026-04273-0）

## 第一遍：研究方法与统计

### 体内实验没有"运动组对安静组"的成瘤比较，题目里"运动抑制增殖"一句找不到对应实验

动物部分做了两批：第一批 6 只裸鼠，运动或安静 30 天后接种 4×10⁶ 个 HCC4006 细胞，再维持 30 天，"tumors were harvested for RNA-seq and qRT-PCR"；第二批 12 只，按 sh-NC 与 sh-POU2F2 分组观察成瘤。结果部分报告的是运动鼠"肺组织"的 RNA-seq 与 qRT-PCR（图 1a、图 S1），以及 knockdown 组的瘤重与 Ki67（图 7）。也就是说，全文没有任何一张图比较运动鼠与安静鼠的瘤体大小、瘤重或生长曲线；第一批动物取出肿瘤后的 RNA-seq 结果也从未在正文出现。题目与摘要的"Exercise inhibits proliferation and induces apoptosis"因此缺少直接实验，只剩"运动使肺组织 POU2F2 下降"这一条间接观察。

### 图 1a 的 n=6 与动物方法的 n=3 对不上

方法写"A total of six SPF-grade male BALB/c nude mice … randomly divided into two groups (n = 3 per group)"，图 1a 图注却写"qRT-PCR analysis of POU2F2 mRNA levels in lung tissues from sedentary and exercise-trained mice (n = 6 per group)"。3 与 6 不能同时为真：若每组 6 只，则总数应为 12 只；若总数 6 只，则每组 3 只。这一处直接决定图 1a 的统计学是否成立——每组 3 只时 t 检验几乎无法评估正态性，且组间差异可能被单只个体主导。

### 十二只小鼠分四组，图 7 只报了两组

方法写"an additional twelve mice were randomly allocated into four groups"，四个条件为 HCC4006＋sh-NC、HCC4006＋sh-POU2F2-1、Calu-3＋sh-NC、Calu-3＋sh-POU2F2-1；图 7 图注只写"for the control group and the POU2F2 knockdown group"。Calu-3 一对组的结果既未呈现，也未说明被合并、被排除或未成瘤。四组各 3 只的设计，若按两种细胞系分别比较，每组 n=3；若合并，则把两种遗传背景完全不同的细胞系并入一个"knockdown 组"，统计单位与生物学单位不符。

### 细胞系无 STR 鉴定与支原体检测，抗体除 Ki67 外均无货号

方法只写三株 LUAD 细胞、BEAS-2B 与 293T"were all purchased from ATCC"，没有短串联重复序列鉴定、没有支原体检测、没有传代次数上限。抗体信息仅 Ki67（Servicebio GB111499，1:600）与二抗（GB23303，1:500）给了货号；POU2F2、SPOCD1、p-PI3K、PI3K、p-AKT、AKT 六种一抗在方法中完全没有出现，稀释比、货号、验证方式（是否用 knockdown 样本验证条带特异性）一概缺失。图 4a 的"p-PI3K 下降而总 PI3K 不变"这一关键判断，因此无法判断是通路抑制还是抗体交叉反应。

### DNA pull-down 的方法与结果描述指向两种不同的实验

方法写"Biotinylated DNA probes … were incubated with cell lysates to allow DNA–protein binding"，结果写"in vitro transcribed POU2F2 protein could be pulled down by a biotinylated oligonucleotide probe"。前者用细胞裂解液（含全部核蛋白），后者用体外转录/翻译的纯化蛋白；两者的对照设置与结论强度不同。若是裂解液，则图 3f 的条带只能说明探针能结合裂解液中某个蛋白，需以 POU2F2 敲低裂解液作阴性对照；若是纯化蛋白，则需给出体外转录翻译体系与蛋白量。文中未说明使用哪一种，也未说明 input 与 Bio-NC 的条带强度关系。

### 统计只写 t 检验与单因素方差分析，没有事后检验、重复测量与多重性

统计段两句话：两组用 Student's t 检验，多组用单因素方差分析，P<0.05。全文未说明每组生物学重复数（CCK-8、EdU、TUNEL、流式各 n=?），未说明方差分析后的两两比较方法与校正（Tukey？Dunnett？），CCK-8 的 24/48/72 h 三个时点未按重复测量处理，图 4、图 6 的多条件比较（sh-NC、sh-SPOCD1、sh-SPOCD1＋SC79、sh-SPOCD1＋LY294002）也未交代比较结构。SC79 与 LY294002 的浓度、处理时长、溶剂对照在全文任何位置都没有给出。

### 图 1c 的三对标本没有定量、没有评分、没有 POU2F2 抗体信息

人组织部分只有"Representative IHC images of POU2F2 in paired tumor (T) and adjacent normal (N) tissues from three patients. Scale bar, 50 μm"，未写纳入的病例数、病理诊断与分期、是否初治、有无放化疗史；未写 POU2F2 一抗来源与稀释度（方法只描述了 Ki67 的染色流程）；未写 H-score 或阳性细胞百分比等半定量方法；也没有任何统计检验。以三例代表性图像支撑"POU2F2 在人 LUAD 中升高"这一跨越体外与体内的连接点，证据层级偏低。

### 缺样本量依据、随机化方法与盲法

两批动物实验均无样本量估算（为何 6 只、为何每组 3 只），"randomly divided"与"randomly allocated"未说明随机化载体（抽签？软件？分层？）。瘤体积每三天测量一次，未说明由谁测量、是否盲法、游标卡尺是否同一人操作；Ki67 阳性率的计数视野数、判读者数量与是否盲法均缺。TUNEL 写"five random fields"，但未说明放大倍数与每组计数字段总数。这些条目缺失使体内结论的可重复性打折。

### 无法核实（需补充材料）

- 运动鼠与安静鼠接种 HCC4006 后的瘤体积、瘤重与生长曲线（第一批动物的成瘤数据）；
- 第一批动物肿瘤组织的 RNA-seq 结果及其与肺组织 RNA-seq 的关系；
- 图 1a 的实际每组动物数（3 还是 6）；
- Calu-3＋sh-POU2F2 一对组的体内结果；
- POU2F2、SPOCD1 及 PI3K/AKT 各抗体的货号、稀释比与验证方式；
- SC79 与 LY294002 的浓度、处理时间与溶剂对照；
- 各体外实验的生物学重复数与独立实验次数；
- 细胞系的 STR 图谱与支原体检测结果；
- POU2F2 免疫组化的抗体与评分方法，三例患者的临床信息；
- 方差分析后的事后检验方法与多重性校正；
- 动物实验的伦理批号与随机化、盲法实施细节。

DeepSeek
