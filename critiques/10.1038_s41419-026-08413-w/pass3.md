# MFAP2 来源的癌相关成纤维细胞促进结直肠癌增殖与转移并抑制 CD8⁺ T 细胞抗肿瘤免疫（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:159；DOI: 10.1038/s41419-026-08413-w）

## 第三遍：写作、报告规范与可复现性

### 同一张图在正文里是免疫荧光，在图注里是免疫组化

结果段写"Immunofluorescence staining of tumor clinical samples revealed that MFAP2 expression is significantly higher in the fibroblasts"（图 1C、D，P < 0.01），图 1C 的图注却是"Representative images of MFAP2 immunohistochemical photos"，图 1D 的量化指标写作"AOD of the positive area"，方法部分给出的也是 DAB 显色加苏木素复染的 IHC 流程。三处对同一组图片的模态描述互相排斥。读者无法判断这组临床证据用的是荧光还是显色，而两者的定量方式（光密度 vs 荧光强度）不可互换，图 1D 的统计因此无法核对。

### 图 1J 与图 1K 的图注一字不差，功能图里混入生物信息学面板

图 1 的 J 与 K 两条图注都是"Western blot bands of MFAP2 in various colon cancer cell lines, CAFs and NFs"，没有任何区分（其中一个显然应为灰度定量）。图 2 标题是"MFAP2 derived from CAFs promotes proliferation and invasion in CRC"，其 J、K、L 三个面板却是 TIMER、CIBERSORT 与 TCGA 的免疫浸润分析，与标题所示的功能实验无关；图注还把 TIMER 的输出写作"MFAP2 scores in the immune microenvironment"，TIMER 并不产出名为"MFAP2 score"的量。这类把生信图塞进功能图的编排，使读者按图题检索时必然错位。

### 细胞数与"Swiss roll"的描述前后冲突

方法写原位接种为"5 × 10⁵ CAFs … mixed with 5 × 10⁵ CT26-Luc cells"，结果段却写"followed by injection (1 × 10⁶ CT26: 1 × 10⁶ CAF) into the cecum"，同一实验的接种量相差一倍且比值表述不同。图 3A 与图 7A 的图注都写"Gross appearance of colorectal tumors using the Swiss roll technique and quantification of tumor volume"——Swiss roll 是把肠管卷起做切片的组织学制片法，不能用它测体积；体积应由游标卡尺按 1/2×长×宽² 计算，这一公式只出现在方法里。

### ARRIVE 2.0 被点名，核心条目却成片缺失

伦理段明确声称"in strict accordance with the ARRIVE guidelines 2.0"。实际可核对的部分只有随机化：Excel 的 RAND() 排序分组写得相当具体，盲法也有一句"investigators responsible for outcome assessment and data analysis were blinded"。缺失的是：样本量依据（只写参考了四篇 Cancer Cell 论文）、纳入与排除标准、人道终点（原位模型固定 4 周处死，未定义瘤负荷上限）、成瘤失败的处理、福利评分与镇痛方案的具体药物剂量，以及每组起始动物数。声称遵循某规范却不逐条落实，比不声称更容易误导读者。

### 数据与代码的可得性声明自相矛盾

DATA AVAILABILITY 写"All data supporting this study are presented in this article and in its Supplementary materials"，CODE AVAILABILITY 紧接着写代码"not publicly available due to data security considerations, but can be obtained from the corresponding author upon reasonable request"。前者排除了额外数据的存在，后者又暗示有未公开的分析代码；方法段另有一句"sequencing data and R scripts … available from the corresponding author upon reasonable request"。单细胞部分整合了 GSE225857、GSE178318、GSE221575、GSE110009、GSE235057、GSE166555、GSE132465 七个公开数据集，但没有说明哪个数据集对应哪张图、纳入/排除标准是什么、整合后的细胞数是多少，也没有任何新产生的测序数据存入公共库。

### 伦理披露涉及两个单位、三个委员会，人类样本没有批号

同一段里出现"Ethics Committee of Nanjing First Hospital"、"Institutional Animal Care and Use Committee of Nanjing Medical University"、"Institutional Animal Care and Use Committee of Nanjing First Hospital, Nanjing Medical University (license number: SYXK (Su) 2021-0007)"三个主体。动物许可证号是设施使用许可（SYXK），不能替代实验方案审批号；人类样本只写"approved by the Institutional Research Ethics Committee"而无批号、无审批年份。对一份包含 30 例以上患者来源原代细胞与组织染色的研究，这是可核验性上的硬缺口。

### 术语与措辞把相关性写成了激活

摘要开头"we identified elevated MFAP2 expression"是描述性的，随后"significantly activated by CAFs-derived MFAP2 in both in vitro and in vivo models"则把整条轴说成已被激活验证。方法部分的免疫荧光流程里出现"the secondary primary antibody was added"这一无法解读的步骤（同一段前后各加了一次二抗）。讨论中"MFAP2⁺ CAFs are associated with resistance to both immunotherapy and chemotherapy"引用的是胃癌文献 59，与本文的 CRC 数据无关，却紧接在本文结论之后，容易被读成本研究的发现。

### 数据、材料与伦理披露

可复现性方面，可肯定的是：抗体信息放入补充表 2、3（尽管主文未列货号），Western blot 声称提供未裁剪原图，随机化方法写得具体，图注普遍给出 n 与检验方法。不足集中在三处：其一，公开数据的版本、纳入标准与图号映射缺失，自产数据无登录号；其二，代码以"数据安全"为由不公开，与期刊的数据政策及同段"按需索取"的表述冲突；其三，人类样本与动物实验的审批号不完整，且未提供患者临床病理特征表，使"MFAP2 高表达与预后相关"这一临床主张无法被独立复核。原代 CAF 作为本研究最核心的材料，既无供者信息，也无入库或分发安排。

### 无法核实（需补充材料）

- 图 1C/D 的实际染色模态（DAB 显色还是荧光）与对应的原始图像；
- 图 1J 与 1K 中哪一个是定量图，以及两张 WB 是否来自同一批细胞；
- 原位接种的细胞数究竟是 5×10⁵ 还是 1×10⁶，以及 Swiss roll 与游标卡尺体积测量的分工；
- 图 3、图 7 每组起始小鼠数与成瘤失败数；
- ARRIVE 2.0 清单中随机化、盲法之外各条目的落实情况；
- 七个 GSE 数据集各自对应的图号、细胞数与质控参数；
- 自产生物信息学结果的存放位置与访问条件；
- 人类样本伦理审批号、年份与知情同意书模板；
- SYXK (Su) 2021-0007 是否覆盖动物实验方案审批；
- 图 2J–L 所用 TCGA 样本量与分组阈值；
- 讨论中关于免疫治疗耐药的表述是否有本文数据支持。

DeepSeek
