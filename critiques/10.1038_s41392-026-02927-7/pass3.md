## 第三遍：写作、报告规范与可复现性

### 数据存放做得比多数同类论文好，但单囊泡原始数据不在库中

数据可得性段给出两个公共库：代谢组为 MetaboLights MTBLS14797（含审稿链接），蛋白质组为 iProX IPX0016706000（含密码 7VXT），这是本批次中披露最具体的一处。缺口在 PBA：12 个样本的单囊泡原始矩阵只以 Data S2 的形式随文发表，没有 DOI、没有库、没有版本号；细胞来源打分表为 Data S1；没有分析代码（EVisualizer 为商业软件封装，参数不可见）。以"单囊泡图谱"为核心卖点的论文，若原始 EV ID–蛋白矩阵不能独立下载与重聚类，"图谱"就无法被他人复核。

### 图注与正文的数字、拼写错误密度偏高

结果段写"a total of 737637, 825220, 865541, 1036906, 769291, 959316, 1009191, 938333, and 1692281 exosomes ... respectively, were respectively, were captured"——"respectively"重复且语句断裂，九个数字与九只 CR 大鼠的对应关系因此只能靠读者自行配对。同类错误还有图 3e 的"protein disgestion and absorption"（应为 digestion）、正文"plazomicin"（应为 plazomicin/plazomicin 拼写本身亦不一致）。图 1b 称"11 plots"评估 CLAD 病理分级，但纵轴列出 11 项指标中同时混入 A 级、B 级这类分级变量与胸膜厚度这类连续变量，图注未说明各自使用的检验。

### Table 2 的行与 P 值错位，基线可比性无法核对

Table 2 中"Recipient age"一行给出 56.60 (5.78)、58.40 (5.68)、54.80 (5.89)，其后紧跟 0.98 与 0.354 两个数；"Prior AR treatment within 3 months"一行给出 20% 对 80%，其对应的 P=0.005 却排在别处。整张表的统计量列与变量行无法一一对应，读者无法判断哪些基线变量真正失衡。而正文只说"Patients whose number of posttransplant days was similar to that of patients with RAS were subsequently selected"，与表中"Time from transplant to sampling 10.00 [10.00, 15.00] 对 40.00 [15.00, 40.00]、P=0.008"直接冲突——声称按移植后天数匹配，实际相差四倍且统计学显著。

### MISEV 关键条目未逐项对照

外泌体鉴定用了 TEM（杯状形态）、纳米流式（粒径）、Western（TSG101、Alix、HSP70 阳性，Calnexin 阴性），细胞裂解物作阴性对照，这一组是规范的。但缺三项：未检测 CD9/CD63/CD81 这三个 MISEV 核心四跨膜蛋白；未做密度梯度或亲和捕获以排除非囊泡颗粒；未报告颗粒数与蛋白量的比值（particles/µg protein）。更需说明的是取材方式——"cryosectioned, dissociated ... at 37 °C for 15 min"，组织解离过程中细胞膜会自发起泡释放囊泡，文中没有设置"解离后立即固定"或"无解离对照"来区分在体循环中的囊泡与制样过程中产生的囊泡。这一问题直接影响"移植物来源外泌体"的定义。

### 方法只写"Student's t 检验"，缺聚类与差异分析的参数

统计段列出 t 检验、Mann-Whitney、Pearson、Spearman 与 Prism，除此之外没有任何模型描述：差异蛋白的筛选阈值、多重比较校正、聚类的距离度量与连接方式、t-SNE 的 perplexity 与随机种子、WGCNA 的软阈值选择依据（给了 power=4 与 7，未给 scale-free 拟合图）、OPLS-DA 的置换检验次数。图 3a、图 4a 的 PCA 与 OPLS-DA 分数图没有标出解释方差比例，也没有标出置信椭圆对应的显著水平。

### 临床样本的收集窗口与"随访"表述有张力

方法写血浆来自"10 patients who were regularly followed up and reexamined between December 2025 and February 2026"，而 Table 2 的中位采样距移植时间为 332.60 天；论文 2026 年 7 月接受，说明采样与投稿几乎同期，属于回顾性选取近期门诊样本。文中未说明这 10 例是连续纳入还是按条件挑选，未给筛选流程（多少例被排除），也未给样本量依据。RAS 的定义（FEV1 降至基线 80% 以下、TLC 降至 90% 以下且不可逆）写得清楚，这一点达标。

### 术语把大鼠模型直接称作 CLAD

结果段写"nine samples from the CLAD group"，指的是 Brown Norway→Lewis 大鼠；摘要标题亦用"graft exosome heterogeneity in CLAD"。CLAD 是人类的临床综合征定义（需肺功能与影像），大鼠模型只能称慢性排斥（CR）。文中同时使用 CR 与 CLAD 指代同一组动物，读者难以分清哪些结论属于模型、哪些属于人类。这一混用还与图 2b、2d 的坐标轴标签"CLAD pathological grade"叠加，使病理评分的人源标准被套用到大鼠切片上而未见说明。

### 数据、材料与伦理披露

伦理披露分两处：动物实验经 West China Hospital 伦理委员会批准（20221229003），临床研究经无锡市人民医院批准（KY23051），均给编号，患者有书面知情同意，这一点齐全。资助为单项 NSFC 82470104，无企业参与，利益冲突声明为无。材料端的短板是：PBA 试剂盒（ExoSeek panel260）只有厂商与城市，无批号；抗体只给货号（ab125011、ab186429、ab181606、10427-2-AP）而无 RRID；ELISA 试剂盒为 ZCIBIO 的人 ILK/MRC1/NT5E，无检测下限与交叉反应说明；质控样本（pooled sample）是否插入 12 个 PBA 样本之间以监控批次，未提及。ARRIVE 2.0 条目基本缺席：无样本量依据、无排除标准、无人道终点、无随机化描述（仅"randomly selected subset"）。

### 无法核实（需补充材料）

- PBA 原始 EV ID–蛋白矩阵的可下载地址与版本；
- 分析代码与 EVisualizer 的具体参数；
- CD9/CD63/CD81 的检测结果与颗粒/蛋白比值；
- 组织解离产生囊泡的对照实验；
- Table 2 中行与 P 值的正确对应关系；
- 10 例患者的筛选流程与连续/非连续纳入方式；
- 临床样本的 PBA 数据或簇水平验证；
- 各抗体的 RRID 与 PBA 抗体批号；
- 质控样本与批次校正记录；
- ARRIVE 2.0 的样本量、排除标准与人道终点；
- 大鼠的 CsA 给药方案与血药浓度；
- 图 1b 中 11 项指标各自的检验方法。

DeepSeek
