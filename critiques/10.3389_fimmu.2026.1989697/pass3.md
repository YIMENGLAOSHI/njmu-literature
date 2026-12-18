# BTNL9 抑制肺腺癌进展，并与肿瘤免疫微环境重塑及线粒体代谢重编程相关（BTNL9 suppresses lung adenocarcinoma progression and is associated with tumor immune microenvironment remodeling and mitochondrial metabolic reprogramming）

*Frontiers in Immunology*，2026 年（17:1989697）

证据基础：全文

## 动物实验未声明 ARRIVE

方法"In vivo tumor model"节交代了品系、周龄、性别、来源、SPF 条件、接种细胞数与给药方案，但未声明遵循 ARRIVE 2.0，也缺随机化方法、盲法（测量与判定是否知晓分组）、排除标准、人道终点、样本量依据与饲养环境细节（笼数、同笼效应）。"randomly allocated"一句而没有随机序列产生方式，在 n=4 的规模下尤其关键：一次不当分配即可完全解释组间差异。

## 方法中的单位与符号错误

瘤内注射剂量写作"50 mL per tumor per injection"（方法"In vivo tumor model"节），按字面为 50 毫升／瘤，显然应为 50 µL；若读者照字面复现，小鼠将立即死亡。类似问题还有"2 DDCt method"（应为 2^−ΔΔCt）、"b-actin"（应为 β-actin）、"1 × 10³ cells"与"1 × 105 cells"混用上标。这些是编辑层面的硬伤，但对实验类论文而言直接损害可操作性。

## 图注与统计的对应关系

统计段声明所有实验不少于三次独立生物学重复，但图 4、图 5（集落、划痕、Transwell）图注只写"quantified using ImageJ"与星号，未标 n、未标检验名称、未标具体 P 值。图 1F（6 对标本 Western）与图 1G（IHC）无任何定量。图 3D 标了 n=4 与 one-way ANOVA 加 Tukey，是全文图注最完整的一处，说明作者有能力写全，其余图属遗漏而非不知规范。

## 抗体与细胞系的可追溯性

自制多克隆抗体未给 RRID、未给抗原序列的氨基酸范围推导、未给效价与工作浓度优化过程，也未给 IHC 的阴性对照。A549、PC9、LLC、HEK293T 描述为"obtained from our laboratory's cell bank"，无来源机构、无货号、无 STR 鉴定、无支原体检测。对以"某基因在细胞系中低表达"为起点的研究，细胞身份与抗体特异性同属基础可核查项。

## 数据与代码

RNA 测序数据上传至 PRJNA1522605，这是本篇可复现性上最实质的优点。但未提供处理后的表达矩阵、差异分析代码、单细胞再分析脚本与细胞注释表；公共数据 HRA001130 的处理只给了 resolution 0.5 等部分参数，"默认参数"以外的选择（如整合方法）无从复原。自制抗体意味着其他实验室即使拿到数据也无法复现蛋白层面的关键结果。

## 讨论结构与文献铺陈

讨论共约十段，其中关于 SPP1 相关髓系细胞、IL-1α 与口腔癌前病变、线粒体转移致 T 细胞衰老的三段（讨论第 2、3 段）与本研究数据仅有远距离类比关系，作者虽逐一加了"rather than direct evidence"的限定，仍占据大量篇幅。相对地，对本文最薄弱的环节——体内样本量与免疫细胞未测——只在局限中一句话带过。讨论的重心配置与证据结构的实际薄弱处不匹配。

## 值得肯定的部分

作者在多处主动限制解释：对 bulk 相关写明"may be influenced by cellular composition and do not establish direct regulation of SPP1 by BTNL9"；对 OXPHOS 写明"the functional contribution of this pathway…remains to be established"；对配体未知写明"remain entirely unknown"。伦理（KXXSC-2026345、IACUC-2412078）与三项基金（Y20212015、Q201919、K20253005）齐备，人类标本豁免知情的理由（回顾性、去标识化、无额外干预）表述规范。这些说明研究的自我认知较为清醒，问题在于标题、摘要与图件的呈现没有跟上这种清醒。

## 术语与体例

文中"LUAD"与"lung cancer"混用（如小鼠模型称"mouse LUAD syngeneic tumor model"，而 LLC 并非 LUAD 细胞系）；"BTNL9"与"Btnl9"在人／鼠之间转换时未在首次出现处标注种属差异；"EC"、"TME"、"TIME"三个缩写在摘要与正文中交替使用，读者需自行对照。上述均属可在一轮校订内解决的问题。

DeepSeek
