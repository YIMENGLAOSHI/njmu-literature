# 中国绝经后女性皮下水性黄体酮的群体药动学模型：以机器学习辅助协变量筛选（*European Journal of Drug Metabolism and Pharmacokinetics*，2026）
证据基础：全文（*European Journal of Drug Metabolism and Pharmacokinetics*，2026;51:773–784；DOI: 10.1007/s13318-026-01048-4）

## 第三遍：写作、报告规范与可复现性

### 注册平台的名称写错了，注册号归属需要更正

摘要写"Chinese Clinical Trial Registry (CTR20221233, registration date: 30 May 2022; prospectively registered)"，方法则写"registered at chinadrugtrials.org.cn under identifier CTR20221233"。"Chinese Clinical Trial Registry"特指 ChiCTR（chictr.org.cn），其编号以 ChiCTR 开头；CTR 开头的是国家药监局药品审评中心的"药物临床试验登记与信息公示平台"。同一注册号被冠以两个不同机构的名称，属于事实性错误，也影响读者核查。另需说明的是，"prospectively registered"的成立需要给出首例受试者入组日期以对照 2022 年 5 月 30 日这一注册时间，文中只给了伦理批准日（2022 年 4 月 1 日）。

### 摘要的 98.9% 与 Key Points 的"over 96%"不是同一个数

摘要写"98.9% of the simulated population achieved a Cavg,ss ≥ 10 μg/L"，Key Points 写"with over 96% of the population achieving the therapeutic threshold"，结论段又回到 98.9%。同一模拟、同一阈值，出现两个区间表述，读者无法判断哪个是最终结果。类似的措辞漂移还出现在集中趋势上：摘要称"the average concentration (Cavg,ss) was 13.3 μg/L"，结果段写"the median steady-state average concentration Cavg,ss was 13.3 μg/L"，讨论写"the median Cavg,ss significantly exceeded the 10 μg/L threshold"——"average"与"median"混用，而本文的阈值比较正是以中位数为基准的。

### 表 2 的 RSE 出现负值，Frel 的标注方式也需统一

表 2 中 Form×Frel 的 Estimate 为 −0.0461，RSE 栏为"−28.2"。相对标准误按定义为标准差与估计值绝对值之比，不可能为负；此处或是把估计值本身误排入 RSE 栏，或是符号沿用了参数值。同一表中 Frel 写"1 (fixed)"，而"Form × Frel"另占一行，二者关系（Frel 为参比制剂、Form×Frel 为试验制剂的相对值）应在新表注中说明，否则读者会误以为模型估算了两个生物利用度。此外，表 2 的 Bootstrap 栏与 Final model 栏并列，却未说明 bootstrap 中协变量效应是否被强制保留在每次重拟合中。

### 结构模型方程只在补充材料，正文读不出模型

正文从头到尾没有写出结构模型的微分方程或参数化形式（二室、一级吸收、Tlag 的位置、Frel 的乘法方式、幂模型的具体写法），只在 2.3.1 与 2.3.2 用文字描述，并指向"Online Resource 1"与补充表 S1、S3。对一篇以"首个 popPK 模型"为核心贡献的论文，正文至少应给出结构方程与协变量模型的完整表达式，以及基础模型的参数估计值，否则模型无法被独立复现。

### 图 2、图 3、图 4 的信息量与图注

图 2 的 GOF 图为四联图，图注说明了蓝、黑、红三条线的含义（identity、y=0 或 ±2、LOESS），但未说明各面板对应的横纵轴变量名，也未给出 CWRES 的分布统计；图 3 的 VPC 图注区分了观测分位数、预测分位数与置信带，这一点写得清楚，但未标注分箱方式（时间 bin 的划分）、每箱观测点数，也没有叠加观测与预测的置信区间对比图，读者无法判断"generally remained within"的程度；图 4 只给中位曲线与 90% 预测带，未给 5th/95th 分位曲线。三张图均无风险表式的样本量标注。

### 利益冲突披露到位，但数据不可得与模型定位之间存在张力

利益冲突栏明确写出 YD、WG、XZ 为长春金赛药业雇员，资助亦来自该公司，通讯作者 FS 为该刊编委（所披露期刊为 *Clinical Pharmacokinetics*，与本文所投期刊不同，属另一处需核对之处）。Data Availability 为"Research data are not shared"，仅提供 R 脚本（Online Resource 3）。作为一项由申办方资助、用于支持固定剂量给药的产品开发型分析，原始浓度数据不共享可以理解，但至少应给出各受试者的给药序列、浓度汇总与个体拟合图，否则外部无法验证 98.9% 这一结论。

### 术语与单位

"Cavg,ss"在文中时而被解释为"average concentration"、时而被解释为"averaged daily progesterone values"（引 ASRM 意见），而后者指的是 24 h 内多次采样的日均值，与 AUCss/τ 在稳态下等价，理应统一说明。单位方面，Cmax 用 μg/L、AUC 用 μg·h/L、CL 用 L/h，前后一致；但"4.88 ± 1.47 μg/L"用于描述 Cmin,ss 时未标明是均值±SD 还是中位数±某离散度，与同段"median 13.3"并列出现，读起来含混。方法中"4 × 10⁶"、"0周"等排版残留虽属技术问题，但同段落中体表面积、体重分层等信息缺失时，这类瑕疵会放大读者的不信任。

### 数据、材料与伦理披露

伦理栏给出上海徐汇区中心医院伦理委员会 2022 年 4 月 1 日的批准与书面知情同意，符合 GCP 与赫尔辛基宣言的表述，注册与伦理的时间顺序也合理。生物分析由"the clinical trial facility of Shanghai Xuhui Hospital"完成，方法只写"validated"，未给线性范围、LLOQ 数值、批内/批间精密度与准确度、稳定性考察结果，这些是浓度数据可信度的基础，也直接决定 1393 个点能否支撑 676 L 的 V2。补充材料提供了 ML 代码（Online Resource 3），这是本文可复现性方面最实质的一项贡献，值得肯定；但代码对应的输入数据不可得，实际只能复现流程而非结果。

### 无法核实（需补充材料）

- 首例受试者入组日期（用于核验"prospectively registered"）；
- 注册平台与注册号的准确归属；
- 摘要 98.9% 与 Key Points"over 96%"的一致版本；
- 表 2 中 RSE 为 −28.2 一栏的实际含义；
- 结构模型与协变量模型的完整方程；
- VPC 的分箱方式与每箱观测数；
- 生物分析方法的线性范围、LLOQ、精密度与准确度；
- 各受试者的个体拟合图与给药序列；
- 模拟人群协变量的抽样来源。

DeepSeek
