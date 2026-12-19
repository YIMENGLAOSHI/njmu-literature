# IFN-γ 通过促进 E3 泛素连接酶 Trim21 介导的 Loxl2 降解保护肾小管上皮细胞免受肾纤维化（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:619；DOI: 10.1038/s41419-026-08850-7）

## 第三遍：写作、报告规范与可复现性

### 动物实验报告缺 ARRIVE 的关键条目

全文未声明遵循 ARRIVE，也未提供清单。随机化只出现一句"处死时间点用随机数字表"，而 IFN-γ 质粒治疗的分组、给药顺序、笼位安排、结果判读盲法均无交代；"Blinding was maintained during the experiment and outcome assessment"没有说明谁被盲、盲到什么程度（病理评分者是否独立于手术者）。样本量写"根据既往经验与同类文献估计"，没有效应量、没有功效计算、没有剔除标准。对以动物实验为主要证据链的论文，这些不是补充材料层面的细节，而是判断内部真实性的核心。

### 图注与正文的基因型不一致，且多图缺 n

Fig. 7 的图注与正文均写"Trim21-/-"，而前文所有功能实验用的是"Tub-Trim21-/-"；同一篇文章对两种不同基因型使用相近缩写，读者无法确认体内挽救实验到底在哪种小鼠中完成。Fig. 4（Co-IP、CHX、泛素化）与 Fig. 6（IFN-γ 剂量/时间曲线）的图注没有给每组 n，也没有说明统计检验；正文只写"n=3"散见于个别图注。对 n=3 的生化实验，缺 n、缺个体点、缺重复批次信息，使"代表性条带"成为唯一证据。

### 数据可得性与图像原始文件

DATA AVAILABILITY 写"数据在文中与补充信息内，或向通讯作者索取"。蛋白组学数据没有存入 ProteomeXchange/PRIDE，没有给项目编号；Western 没有提供未裁剪原图；IHC 没有提供全片扫描或染色对照。Cell Death & Disease 所属的 Nature 系列对源数据（Source Data）有明确要求，本文未见对应文件。以"向作者索取"作为唯一途径，在 2026 年的图像密集型论文中已不足以支撑可复核性。

### 方法描述中的具体错误与含混

引言写"Trim2-null mice exhibit a normal phenotype"，把 Trim21 写成了 Trim2，属于基因名错误；qRT-PCR 的相对定量写成"2 ΔCT, in which ΔCT = CT gene – CT control"，若按字面理解应为 2^(−ΔCT)，公式缺少负号（也可能是排版丢失），但这正好说明方法段落缺少校对。IFN-γ 质粒的构建（启动子、载体骨架、注射剂量、注射体积、表达时长）只有"tail vein injection"一句；Loxl2 siRNA 只给"Loxl2-specific and control siRNAs"，无序列、无敲低效率、无脱靶对照。这些细节决定他人能否重复"IFN-γ 依赖 Trim21"这一关键实验。

### 伦理与人体样本的报告

动物伦理给了 IACUC 编号（IACUC-2112054），人体部分只写"approved by the Institutional Review Board"，没有批号；知情同意写明，值得肯定。但人类样本的性别、年龄、eGFR、蛋白尿、免疫抑制治疗全部留在 Supplementary Table 1，正文没有任何摘要性描述。对一项把"人类病肾 Trim21 升高"作为立论起点的研究，读者至少应在正文看到这 20 例的基本构成与纤维化分级，否则无法判断"fibrotic kidneys"是否真的代表了作者想说的疾病谱。

### 结论措辞与证据层级的错位

摘要与讨论使用"establish a novel IFN-γ/Trim21/Loxl2 pathway""position Trim21 as a potential therapeutic target"，而正文的关键环节——Loxl2 交联活性、小管特异性体内挽救、全身 KO 与 Tub-KO 的净效应——都未闭合。作者在讨论中对手册性矛盾（文献 34）的处理是诚实的，但在摘要中没有保留这份谨慎。更合适的表述是"在急性损伤模型中，小管 Trim21 的缺失加重纤维化，IFN-γ 的保护作用在 Trim21 缺失时消失"，把"通路已建立"改为"通路被提出"。

### 无法核实（需补充材料）

ARRIVE 清单；IFN-γ 质粒的构建与剂量；Loxl2 siRNA 序列与效率；蛋白组学原始数据与检索参数；未裁剪 Western 原图；人体 IRB 批号；20 例患者的临床摘要；Fig. 7 的基因型确认（基因分型胶图）——正文与可见补充材料均未提供，本批判无法核实。

DeepSeek
