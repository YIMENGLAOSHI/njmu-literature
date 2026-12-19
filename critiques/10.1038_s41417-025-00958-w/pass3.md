## 第三遍：写作、报告规范与可复现性

### 图 5 的面板字母在正文与图注之间互换

正文写"the results from the tumor wight (Fig. 5C) are similar to the results from tumor growth, while there is no significant difference among mice body weight (Fig. 5D)"；图 5 的图注却写"C Mice body weights of mice treated..."与"D Tumor weights from mice treated..."。同一幅图里，瘤重与体重的面板编号被对调，读者按正文查图会得到相反的结论（体重有差异或瘤重无差异）。这类错位在只有三个治疗组的图里出现，说明图注与正文未做过对照校读。

### 图 4 的面板从 G 跳到 J，缺 H 与 I

图 4 的图注序列为 A、B、C、D、E、F、G、J，没有 H 与 I。图注中对应的七条描述与正文提到"Fig. 4F, G"（凋亡）与"Fig. 4D"（Sanger）能对上，但 J 面板"statistical results of EVsRNP promoting the apoptosis"在正文里未被引用（正文只写到"higher apoptosis (Fig. 4F, G)"）。缺失的两个面板是漏排还是被删，无从判断；若被删，正文的引用应同步修改。

### Graphical Abstract 的标题重复粘贴

首页的图形摘要标题写作"Graphical AbstractGraphical Abstract"，同一行出现两次。这是排版层面的失误，但它与全文的语言问题指向同一处：引言前两句几乎逐字重复（"Gene editing could modify the targeted genome in a precise and permanently manner..."与"Gene editing allows for precise and permanent modifications..."），讨论中关于 EV 与病毒载体、LNP 优劣的段落长达五段，与本文数据无关，属于教科书式铺陈。

### 关键序列与质粒信息不在正文

sgMcl1 的靶序列、PAM、所在外显子、sgGFP 的序列在正文中均未出现，只提到"U6-sg-Mcl1"质粒；方法写"Plasmids are available from the corresponding author upon request"，没有目录号、没有 Addgene 存放。对一篇以"编辑 Mcl1"为核心的研究，靶序列是复现的第一要件，缺此一项，读者无法判断编辑位点是否落在功能域、也无法自行设计对照 sgRNA。引物、测序峰图、原始凝胶图同样未提供。

### 资助声明缺失

全文有作者贡献、利益冲突与附加信息，但没有基金（funding）段，也没有致谢。所有作者分属南京医科大学附属逸夫医院、第二附属医院与复旦大学附属妇产科医院，跨单位合作通常涉及至少一项基金支持；缺失资助声明在 *Cancer Gene Therapy* 的投稿要求中属必填项，也使读者无法判断研究是否受企业资助（若受资助则涉及利益冲突判断）。此外，作者贡献段对四位作者的描述均为"extract raw data"或"review/read and edit manuscript"，没有人被标注为完成动物实验、EV 制备或电生理类关键操作，读者无法据此追踪各图数据的责任人。

### 动物伦理编号疑为设施许可证而非方案批号

Study approval 段写"All animal procedures were performed in accordance with the protocol approved by the Institutional Animal Care and Use Committee at the Fudan University (SYXK2020-0032)"。SYXK 编号在中国属实验动物使用许可证，不是 IACUC 的方案批准号；人体标本的 2019-77 则是方案号。两者混用使动物实验的具体批准范围（动物种属、数量、肿瘤体积上限）无法核对。ARRIVE 2.0 要求的随机化、盲法、样本量依据、人道终点、最大肿瘤负荷均未完整报告，只有"with a blinded method"一句。

### 术语与用词问题影响机制表述

摘要与正文反复使用"endogenic"（应为 endogenous）、"artificial EVs"与"engineered EVs"混用、"sorted by the Lamp2b"（分选机制被写成被动筛选）、"the Cas9 RNP were sorted"（主谓不一致）。讨论把 PhoCl 描述为"protein linkers for the drug delivery field"，但本文并未展示光控释放的实验，术语的确定性超过了证据。方法中"the FBS were ultracentrifuged to exclude the FBS-EVs"未给转速与时长，去 EV 血清的制备无法复现。

### 数据、材料与伦理披露

数据披露为"available on request from the corresponding author"，没有测序数据、没有原始影像、没有颗粒追踪原始文件；本文的 Sanger 峰图是唯一的一手编辑证据，却未以可机读形式共享。材料端：细胞系只写"purchased from Chinese Academy of Sciences"，无 STR 鉴定与支原体检测；抗体给了货号（CD63 ab134045、Alix ab275377、Tsg101 ab133586、Lamp2b ab18529、Cas9 ab189380、MCL1 ab32087）但无 RRID 与稀释比（仅 MCL1 标 1:200）；ELISA 试剂盒只有厂商与货号。伦理端人体 2019-77 有知情同意声明，动物端编号性质存疑，两者都需要补充。

### 无法核实（需补充材料）

- sgMcl1 与 sgGFP 的靶序列、PAM 与外显子位置；
- 质粒图谱与存放库；
- 去 EV 血清的离心参数；
- 细胞系的 STR 与支原体报告；
- 抗体的 RRID、稀释比与批次；
- Sanger 峰图的原始 ab1 文件；
- 图形摘要重复标题是否为排版错误；
- 图 4 缺失的 H、I 面板；
- 资助来源与是否有企业参与；
- 动物实验的方案批准号与批准范围；
- 最大肿瘤体积与人道终点；
- 是否向公共库提交任何序列或影像数据。

DeepSeek
