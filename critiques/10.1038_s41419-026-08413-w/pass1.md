# MFAP2 来源的癌相关成纤维细胞促进结直肠癌增殖与转移并抑制 CD8⁺ T 细胞抗肿瘤免疫（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:159；DOI: 10.1038/s41419-026-08413-w）

## 第一遍：研究方法与统计

### GEPIA2 的对照构成被写成"349 名健康志愿者"，且只报 P<0.05

方法段称 GEPIA2 分析"included 349 healthy volunteers and 275 CRC patients"。GEPIA2 的正常对照是 TCGA 正常组织与 GTEx 合并后的集合，并非 349 名健康志愿者；其中相当部分来自 GTEx 的尸体取材结肠，与 TCGA 肿瘤在取材流程、建库批次上完全不同，图 1A 的组间差异至少有一部分来自平台与批次。结果只写"P < 0.05"，在 n≈624 的量级下这一阈值对应的效应量可以极小，却未给确切 P 值、log2FC 或置信区间。图 1B 的生存分析同样只有 P = 0.048，没有 HR、95%CI、分期校正与 number at risk，按中位数二分后的 0.048 处在临界带，随访截断点或分组方式稍变即可翻转方向。

### 原代 CAF/NF 的供者数、配对关系与传代全部缺位

方法写"Cells up to the 10th passage were used for subsequent experiments"。原代成纤维细胞到第 10 代时 α-SMA、FAP 等活化标志与增殖能力都会漂移，而全文未说明细胞来自多少例患者、每例是否同时取肿瘤与癌旁、NF 是否与 CAF 同源配对培养。图 S1 承担了 CAF/NF 的鉴定，主文只以一句"the identification … was shown in Fig. S1"带过，未列所用标志物组合（是否含 EpCAM 阴性排除、CD31 阴性排除）。图 1C/D 的临床染色写作"n = 3 or 6"，既未说明是患者数还是切片数，也未给这组患者的部位、分期与取材时间。这是"CAF 高表达 MFAP2"整条论证的地基，却最不透明。

### 共培养的物理参数与剂量无法复现

"seeding 1 × 10⁷ cells/mL of CAFs … with 2 × 10⁶ cells/mL of SW620 or HT29 cells in a 24-well Transwell chamber. The co-culture was maintained for 10 days"。24 孔上室加入 1×10⁷/mL 的 CAF 悬液，接种体积未给；10 天内的换液次数、培养基、血清批次均未描述。表型读数（Transwell 侵袭、CCK-8）在 10 天间接共培养之后进行，此时的差异既可来自 CAF 分泌的 MFAP2，也可来自 10 天内的细胞密度、营养耗竭与 CAF 沉积的细胞外基质——后者本身就会改变基质胶的力学性质。rMFAP2 只取 200 ng/mL、24 h 单一剂量与单一时间点，没有剂量曲线，也没有与共培养上清中 ELISA 实测的 MFAP2 浓度（图 S6A）作比较，因此"该浓度是否接近生理暴露"无法评估。

### 人 CD8⁺ T 细胞与异体细胞系共培养被称作"syngeneic"

"1 × 10⁷ cells/mL of syngeneic activated CD8⁺ T cells … at a ratio of 5:1 (effector cells to CRC cells) for 8 h"。SW620、HT29 与来自外周血的 CD8⁺ T 细胞并非同基因，HLA 背景不匹配，8 小时杀伤本身就是异体识别，与抗原特异性杀伤是两回事。阴性磁选后未报纯度（CD3⁺CD8⁺ 百分比），未报活化标志（CD25、CD69），未做自体或 HLA 配型对照。效应细胞 1×10⁷/mL 在 48 孔板内也不是可实现的工作浓度。CCK-8 之前用 300 rpm 三次振荡把 T 细胞"抖下来"，再"collect an equal number of alive SW620 or HT29 cells"——活细胞如何计数、是否台盘蓝排除、贴壁细胞丢失如何校正，全部未写。

### 全长 ITGB8 在大肠杆菌中表达，体外互作的折叠前提未验证

GST pull-down 使用 BL21(DE3) 表达的 His-ITGB8 全长（769 aa）与五个重叠片段，0.5 mM IPTG、16 ℃ 诱导 10 h。整合素 β 亚基需要与 α 亚基共折叠并由伴侣蛋白辅助，单独在大肠杆菌中表达的全长 β8 通常以不溶或错误折叠形式存在；文中未给可溶组分比例、圆二色谱或与 αv 共表达的任何证据，却以"His-ITGB8 全长可结合 GST-MFAP2"支持直接互作。GST 单独作阴性对照是规范做法，但缺少无关 His 标签蛋白对照、缺少结合常数（Kd 或 SPR/ITC）测定；ARG57 仅做单向突变，未在 MFAP2 一侧做对应突变，也未做竞争肽。β8 在体内只与 αv 配对，全文未检测 αv，也未用抗 αv 封闭抗体验证结合发生在细胞表面。

### ETS2→CYP27A1 只有 PROMO 预测与蛋白相关，没有 ChIP 与报告基因

正文写"we predicted the transcription factor of CYP27A1 to be ETS2 using PROMO"，随后仅凭 ETS2 敲低/过表达后 CYP27A1 蛋白的升降（图 6B–D）断言转录激活。全文没有 CYP27A1 启动子克隆、没有荧光素酶报告基因、没有启动子截短或 ETS 结合位点突变、也没有 ChIP-qPCR（补充材料中同样未见对应图号）。同理，摘要中"ERK1/2 phosphorylates and activates ETS2"引自文献 39，本文从未检测 p-ETS2(Thr72)，只测总 ETS2 蛋白，磷酸化环节在本文是引用而非数据。

### 27-HC 的定量依赖单一 ELISA，剂量在正文中缺席

"CD8⁺ T cells were treated with a gradient of 27-HC concentrations"与"in the presence of cholesterol"两处均未给浓度、溶剂与处理时长，图 6H–J 的剂量轴只能从图上读取。27-HC 用 AFSBio JL52473 竞争法 ELISA 测定，未做 LC-MS/MS 交叉验证，未报与其他氧固醇的交叉反应率；肿瘤组织匀浆直接上样，未做脂质提取或皂化，基质效应未知。以单一免疫学读数支撑"MFAP2 经 27-HC 抑制 CD8⁺ T 细胞"的定量主张，方法学强度不足。

### 统计：LSD 事后检验、多组用 t 检验、重复类型不分

"one-way ANOVA … followed by the LSD post hoc test"——图 6、7 中同时比较 3–5 个处理组，LSD 不做族错误率控制，任何一组与对照的差异都会以名义 0.05 判为显著。图 3、7 的肿瘤体积随时间变化属重复测量，却按终点一次性比较。结果段"Data are expressed as mean ± SD from at least three independent experiments"把技术重复与生物学重复合并表述，图 4、5、6 的 n=3 究竟是三次独立转染还是三孔培养，读者无法判断。样本量写"based on experimental designs reported in previously published high-quality studies [27–30]"，等于没有依据；动物实验 n=6 的功效与可检出效应幅度均未估算。

### 无法核实（需补充材料）

- 原代 CAF 与 NF 的供者例数、同源配对关系、传代次数分布，以及图 S1 所用的标志物组合；
- 图 1C/D 中"n = 3 or 6"对应的患者数与切片数，以及这批患者的部位、分期、术前治疗史；
- 临床样本的伦理批号与知情同意书的获取时间（正文只写"written informed consent was obtained"）；
- 共培养上清中 MFAP2 浓度随时间的实测值，用于判断 200 ng/mL 是否落在生理区间；
- rMFAP2 的货号、纯度（SDS-PAGE 或质谱）、内毒素水平与活性批次；
- His-ITGB8 全长与各片段的可溶比例、折叠状态验证；
- CD8⁺ T 细胞磁选纯度、活化状态与 HLA 配型信息，以及 8 h 杀伤中效应细胞与靶细胞的存活基线；
- 27-HC 与胆固醇的工作浓度、溶剂（乙醇还是环糊精包合）及处理时长；
- CYP27A1 启动子的荧光素酶与 ChIP 结果（若已做，需给出图号与引物）；
- 图 3、图 7 各组的起始小鼠数、成瘤失败与中途剔除情况；
- 肿瘤生长曲线的重复测量模型与多重比较校正方式；
- 补充表 2、3 中的抗体货号、克隆号与稀释度是否覆盖全部主文抗体。

DeepSeek
