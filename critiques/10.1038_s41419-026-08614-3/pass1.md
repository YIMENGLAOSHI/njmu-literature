# TPTE：一个睾丸特异的 PTEN 家族成员，通过合成 PI(4,5)P₂ 驱动精子发生（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:378；DOI: 10.1038/s41419-026-08614-3）

## 第一遍：研究方法与统计

### 两组比较用了 Dunnett，多组比较也用 Dunnett

统计段写"one-way ANOVA followed by Dunnet's multiple comparison test"用于"gene expression data, intensity of PI(4,5)P2 and fertility analysis"，两组比较则用"two-tailed Student's t test"。图 3D 的生育力实验只有 Tpte⁺ᐟ⁺ 与 Tpte⁻ᐟ⁻ 两组（n = 5），却标为 one-way ANOVA 加 Dunnett——Dunnett 的设计前提是多个处理组与同一个对照比较，两组时它与 t 检验等价但自由度算法不同，标注方式说明作者是按"有没有多组"机械套用，而不是按数据结构选择。图 1B 的 PI(4,5)P₂ 强度跨越五类细胞（n = 30、26、40、22、23）同样用 Dunnett，但比较的是细胞类型而非处理组，参照组为哪一类未说明。

### "至少三次生物学重复与技术重复"这句话掩盖了真实的 n

方法写"The data are presented as the mean ± standard deviation (SD) of at least three biological and technical triplicates tests"。而各图的 n 实际是：图 3F–J 的精子参数与形态 n = 5（每只小鼠？每次射精？），图 4A 的细胞计数 n = 4，图 4C/D 的 TUNEL n = 3，图 4K–O 的免疫印迹 n = 4，图 6F–H 的核糖体蛋白 n = 4，图 6L 的 qPCR n = 3。把技术重复写进"生物学重复"的同一句里，使读者无法判断 3 是三次独立取材还是三次上样；对免疫印迹而言，n = 4 若指四只小鼠，则需说明每只跑几遍胶、以哪一遍定量。

### 精子的计数单位与形态学判读规则都没给

图 3F 的"sperm count"只写"n = 5, two-tailed Student's t test"，没有单位（每只小鼠、每侧附睾、每 µL 还是每 10⁶）；CASA 用 IVOS II，在 TYH 液中 37 ℃ 平衡 5 min 后测量，未说明每份样本分析几个视野、最少分析多少条精子、是否重复上机。图 3J 的尾部畸形率同样没有分母（每只计数多少条、几人判读、是否盲法）。图 5C 的 caput/corpus/cauda 三段比较 n = 3，每段计数多少条未写。精子形态是本研究最重要的表型之一，其测量学基础却是全文最薄弱的一环。

### 曲细精管分期计数存在选择偏倚的风险

方法写"five sections were randomly selected from each testicular tissue sample"，"Seminiferous tubules with a round lumen morphology at stages Ⅶ–Ⅷ and XI were selected for analysis"。先随机选片、再按"管腔呈圆形"筛选小管，等于在计数前引入了形态学筛选：Tpte⁻ᐟ⁻ 若存在管腔扩张或细胞排列紊乱，"圆形管腔"的小管就不是随机样本，而是被优先选中的"看起来正常"的小管，这会系统性低估病变。正确做法是对全部小管按分期无偏计数，或至少报告被排除小管的数量与原因。文中未给被排除比例。

### PI(4,5)P₂ 的定量只有抗体荧光强度，且 n 是细胞截面

图 2F 的量化写"n = 9 for cell cross sections per group"，图 1B 写各类细胞 n = 22–40。PI(4,5)P₂ 用 Echelon 2C11 抗体做免疫荧光，强度以 ImageJ 读取，全部来自固定后的单层细胞或切片；抗体识别依赖固定方式（3% 戊二醛、4 ℃），而 PI(4,5)P₂ 在膜上成簇分布，荧光强度与脂质摩尔量之间没有确定的换算关系。全文没有磷脂的质谱定量（如 PI(4,5)P₂ 的 LC-MS/MS 或 ³²P 标记），也没有测 PI(3,4,5)P₃；九个"细胞截面"来自同一次转染，属伪重复，不能作为独立重复的 n。

### 酶学实验用的是截短体，底物浓度与时间都是单点

全长 TPTE 在 HEK293T 中"was not successfully overexpressed"（图 2D），因此所有催化实验改用 331–664 aa 的 C 端截短体——该构建体去掉了全部跨膜段，其亚细胞定位与底物可及性都与天然蛋白不同。Malachite green  assay 用 1 mM PI(3,4,5)P₃、37 ℃、1 h、单点读数，未做底物浓度梯度（无法得 Km/Vmax），未与 PTEN 催化域平行比较活性，也未做磷酸酶通用抑制剂（如 Na₃VO₄）对照。TPTE-Mut 同时突变了 WPD 环的天冬氨酸与 HC(X)₅R 的半胱氨酸，两个位点一起改动，无法判断哪一个残基决定催化。

### 蛋白组学没有重复数与多重检验校正的说明

方法写"Statistical significance was determined using the unpaired two-tailed Student's t test. A protein with P value < 0.05 and fold change > 2 was considered significantly differentially expressed"，未写 TMT 的通道数、每组几只小鼠、是否有技术重复；在数千个蛋白上做逐蛋白 t 检验而不做 FDR 控制，假阳性数量可观。结果报出"1454 upregulated and 180 downregulated proteins"，上调是下调的八倍，这种极端不对称更像样本制备或归一化偏移（TMT 的比例压缩、上样量差异），而非纯生物学效应，文中未做任何讨论。

### 多聚核糖体梯度被当作翻译效率的直接读数

图 6I 给的是 254 nm 吸收曲线（"ribosome profiles"），图 6M 给的是 Pdlim1 mRNA 在各蔗糖梯度组分中的分布。作者据此写"indicating increased translation efficiency"。多聚核糖体位移只是翻译效率的间接指标：需要嘌呤霉素掺入（SUnSET）、³⁵S 标记或 Ribo-seq 才能定量翻译速率；而且梯度实验未给每条曲线的 A260 总量、未做 RNA 完整性检测、未说明是否在同一天同一梯度上平行跑对照与敲除样本（跨批次梯度的沉降行为不可比）。

### 无法核实（需补充材料）

- 精子的计数单位（每只、每侧附睾或每 µL）与每次 CASA 的精子条数下限；
- 尾部畸形率的判读人数、盲法与否与每只计数条数；
- 曲细精管分期计数中被排除小管的比例与原因；
- PI(4,5)P₂ 荧光定量的独立转染次数（而非细胞截面数）；
- 是否有磷脂质谱或 PI(3,4,5)P₃ 的直接测定；
- Malachite green 实验的底物浓度梯度与 PTEN 平行对照；
- TMT 的通道数、每组动物数与 FDR 控制方式；
- 多聚核糖体梯度的上样量与批次安排；
- 免疫印迹 n = 4 对应的动物数与上样重复；
- 是否做过盲法与随机化分组的具体描述。

DeepSeek
