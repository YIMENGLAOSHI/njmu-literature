# CRISPR/Cas9 基因组编辑鉴定六个睾丸表达基因在小鼠中对显性雄性生育力各自非必需（*Journal of Biomedical Research*，2026）
证据基础：全文（*Journal of Biomedical Research*，2026;40(4):410–424；DOI: 10.7555/jbr.39.20250247）

## 第三遍：写作、报告规范与可复现性

### 对照 ARRIVE 2.0，动物实验的关键条目成片缺失

文中只给出 IACUC 批号（IACUC-1912049）与"in compliance with guidelines"一句。ARRIVE 要求交代的十项核心信息中，至少六项缺失：样本量依据（为何每系 3–4 只）、随机化（突变鼠与对照如何分配到检测批次）、盲法（组织学与精子形态判读是否盲）、纳入与排除标准（有无剔除病鼠）、人道终点、以及雌鼠是否在多个雄鼠间重复使用。方法中"at least three wild-type and gene-edited male mice"这一措辞，既未说明是下限还是实际数量，也未说明如何确定。

### 表 1 的窝仔数无法相互还原

Tekt3 一行：66 只幼仔、8 窝、每只雄鼠窝数 3、3、2、窝仔数 8.33±0.58。66/8=8.25，与 8.33 不符；若按每只雄鼠的均值再取平均（0.58 的 SD 对应 8、9、8 之类取值），三次之和应为 25，合计 67 只而非 66。Mlf1 一行 150 只、16 窝，150/16=9.375，表中写 9.50±1.00。差异可用"以每只雄鼠为单位先算均值再平均"解释，但表注只写"male-level mean litter size (mean ± SD)"，未说明是否为未加权平均，读者无法复算。表注还声明检验以雄鼠为单位，却未给出各雄鼠的原始窝仔数。

### 图 1B 与 1C 复用公共数据但未给可追溯信息

图注写"Data sourced from the GTEx public database"（人）与"Data sourced from published literature[24]"（鼠）。没有 GTEx 版本号或访问日期，没有组织纳入数量，没有说明表达量单位（TPM？log2 转换？），也没有说明第 24 号文献的具体数据集。作为对比分析，这两张图承担着"六基因在睾丸高表达"这一入选条件的证据功能，却无法回溯。

### 术语在 fecundity、fertility、sterility 之间随意切换

题目用"overt male fecundity"，摘要用"overt male sterility"与"overt male infertility"，讨论用"not individually essential for male reproduction"。fecundity（产仔能力）与 fertility（受精能力）在生殖生物学中有明确区分，前者可由窝仔数近似，后者需受精率或体外受精数据。本文只测窝仔数，却三词混用，使读者无法判断作者主张的到底是哪一层。

### 参考文献与所支撑的论断不匹配

引言写"approximately 99% of mouse genes having a human counterpart[9]"，而文献 9 是 Lu 等 2019 年发表于 *Biology of Reproduction* 的"30 个睾丸富集基因对雄性生育力非必需"，与小鼠—人类基因同源性无关。第 1 节描述 EFCAB7 位于纤毛膜、TMSB15A 位于胞质时引用文献 15，而文献 15 是 UniProt 网站 API 的方法学论文，用它作为亚细胞定位的依据不合规范，应引原始定位研究或数据库条目本身。

### 讨论中出现一段与本研究无关的方法学倡议

讨论用一整段提出"supervised machine learning could be applied to identify essential genes for male reproduction"，并引用一项把减数分裂必需蛋白富集度从 6.54% 提升到 49.30% 的研究。本文未做任何机器学习分析，这段内容与六条突变系的表型数据没有连接，属于对领域前景的泛论。放在一篇以阴性表型为主的论文里，容易被读成对自身方法局限的补偿性论述。

### 数据、材料与伦理披露

Data Availability 为"will be shared on reasonable request to the lead contact"，突变系声明"will be made available as bioresources on reasonable request"，均未指定保种机构（如 JAX、MMRRC 或国家资源库）与获取条件；对一份以"提供生物资源、避免他人重复劳动"为核心价值的研究，按需索取会使资源实际不可及。测序数据、原始 Western 膜图、CASA 原始输出均未提供。伦理方面只有一个 2019 年的批号覆盖六条品系的构建与多年表型实验，未说明是否续期或另有批准。值得肯定的是，期刊明确披露通讯作者为该刊主编并说明其回避编辑决策、由至少两位外审独立评审，这一处理符合规范。

### 无法核实（需补充材料）

ARRIVE 关键条目的实际执行情况（随机化、盲法、排除标准）；各雄鼠的原始窝仔数据；GTEx 版本与文献 24 的数据集编号；突变系的保种与分发渠道；IACUC 批号是否覆盖全部年份与全部品系；Western 原始图像。

DeepSeek
