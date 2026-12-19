# CR3 依赖的小胶质细胞突触清除在系统性炎症中驱动帕金森病进程（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:319；DOI: 10.1038/s41419-026-08557-9）

## 第一遍：研究方法与统计

### 每组分配 10 只，图注里只剩 4–6 只，缺的动物没有交代

方法写小鼠"randomly divided into groups (n = 10)"，AAV 注射段也写"n = 10 in each group"。实际进入统计的数量是：图 1B/C 的 TH 免疫印迹 n = 4，图 1D/E 的 TH 免疫组化 n = 6，图 1F/G 的突触点 n = 5，图 2C/D 的 CD68 n = 4，图 3 各面板 n = 4，图 5C/D n = 4。同一批动物在不同读数上被取用不同数量，却没有任何一处说明是分批取材、样本损耗还是中途死亡。4 周 AAV 表达期加 4 天 LPS 注射、再养到 14 天，这一流程中出现动物丢失是常态，但按 ARRIVE 的要求必须报告每组起始数、死亡数与剔除理由；本文一项都没有。

### 把 217 个细胞当作 217 个独立样本，是典型的伪重复

图 6B 的图注写"SYP⁺ puncta within microglial lysosomes (n = 217 cells from 16 mice, 4 mice per group)"，图 6H 的胞体面积 n = 235 cells，图 6I 的 lacunarity n = 260 cells，图 6J 的 Sholl 分析 n = 119 cells。统计把每个细胞视为独立观测，而真实的独立单位是 16 只小鼠（每组 4 只）。同一只小鼠内的 10–15 个细胞共享切片、染色批次与成像条件，方差被系统性低估，自由度被虚增十余倍；正确做法是线性混合效应模型（动物为随机效应）或先按小鼠求均值再做组间比较。本文全部形态学与吞噬定量都受此影响，而图注中的显著性星号正是建立在这一错误自由度之上。

### 两组之间的设计被套上 two-way repeated-measures ANOVA

图 4、图 5、图 6 的图注统一写"Two-way repeated-measures ANOVA followed by Tukey's multiple comparisons"。以图 4A–D 为例，处理因素是 LPS（有/无）与基因操作（对照/CR3 敲低），两者都是组间因素，没有重复测量；图 5 的 TH⁺ 计数同理。把组间设计当重复测量处理会改变误差项与自由度，Tukey 的校正也随之失真。图 1–3 用的是 one-way ANOVA 加 Tukey，两种模型在同一批数据上混用，却没有说明选择依据。方法段还写"Unpaired Student's t test applied for comparisons between two groups"，但全文没有一个两组的独立比较标注为 t 检验。

### LPS 模型自身没有被验证，外周炎症与中枢反应的连接是断的

模型为 1 mg/kg 腹腔注射、连续 4 天、末次注射后 1/7/14 天取材。全文没有测血清或脾脏的 IL-6、TNF-α、IL-1β，没有报体重与摄食量变化，没有配对喂养对照，也没有评估血脑屏障通透性。LPS 引起厌食与体重下降，而热量限制本身即可改变突触蛋白与胶质形态；缺少配对喂养组，"突触丢失源于小胶质细胞吞噬"与"源于全身应激与营养摄入下降"无法区分。文中唯一的系统性炎症证据是"bacteria that elevate LPS levels"这类引言表述，属于背景而非本研究的测量。

### AAV9 加 Iba1 启动子被当作小胶质细胞特异，转导特异性没有量化

方法写"AAV9 viruses … expressing mouse CR3 siRNA … under the Iba1 promoter were microinjected bilaterally into the SNc"，并用 AAV-ZsGreen 共注射做可视化。AAV9 在脑内可高效转导神经元与星形胶质细胞，Iba1 启动子片段也并非只在小胶质细胞中沉默；微注射到 SNc 后，多巴胺能神经元恰好是转导热点。文中仅以免疫染色共定位（补充图 7C–H）声称"microglia-specific"，没有给出 GFP⁺ 细胞中 Iba1⁺、NeuN⁺、GFAP⁺ 各自的比例。若相当一部分病毒进入神经元，则"小胶质细胞特异性 CR3 敲低"的整个因果归因都需要重写。

### "CR3 knockout"与 siRNA 是两件事，全文交替使用

方法段明确写"Primary microglia were transfected with siRNAs targeting CR3"，补充图 4 也是 siRNA 的敲低效率；但正文图 4E–H 与补充图 6 反复写"CR3 knockout in microglia"、"CR3-deficiency microglia"。siRNA 只能部分降低 CD11b 表达，不能称为敲除，也不等同于 Itgam⁻ᐟ⁻ 小鼠。全文没有使用 Itgam 或 C3 基因敲除小鼠，而这两条品系在文献中可得；缺了遗传学零假设，无法排除 siRNA 的脱靶与部分敲低带来的残余功能。

### 吞噬与突触点这两类读数，分别缺过程证据和体积校正

图 2G–J 与图 6A–F 的流程是：用 Imaris 的 Surface 功能重建 Iba1⁺ 小胶质细胞，以其表面遮蔽 CD68 通道，再以 CD68⁺ 表面遮蔽 SYP 或 PSD-95 通道，统计"完全落在 Iba1⁺CD68⁺ 表面内"的突触点体积。该流程测的是三通道信号在三维空间中的包含关系，表面光滑参数由操作者设定而文中未给，也未做参数敏感性分析；CD68 是溶酶体富集的清道夫受体，也存在于质膜与内体，并非 phagolysosome 专属标志，缺 LAMP1 共定位、pHrodo 或荧光微球吞噬实验与活细胞成像，"突触被吞入并进入溶酶体"这一过程描述超出了方法能提供的信息。

另一类是突触点密度的定量：图 1F/G 的 SYP 与 PSD-95 点以"每视野"计，未做立体学估计，也未校正切片厚度、组织收缩与取材部位差异；TH⁺ 计数虽称用 MBF Stereo Investigator，却未说明是光学分馏器还是剖面计数，也未给计数系数。形态学的 fractal 与 Sholl 分析只给 n 与检验，未给针孔、激光功率、增益等决定突起可分辨度的参数。免疫印迹中 SYP 抗体写作 1:30000，而免疫荧光为 1:200，相差 150 倍，两套读数之间的定量关系无从建立。

### 补体抑制剂的浓度、给药窗口与补体来源都未定义

离体实验用 pegcetacoplan acetate 1 μM 预处理 1 小时后再加 LPS（100 ng/mL，3 天共培养）。pegcetacoplan 是 compstatin 类似物，需与 C3 结合才能抑制级联，而共培养体系中的 C3 来自何处（胎牛血清是否热灭活、微胶质细胞自身分泌）未交代；没有浓度梯度，没有 C3a/C5a 受体拮抗剂对照，也没有测上清中 C3a 的生成量以证明靶点被抑制。因此"抑制 C3 即可保护突触"只能说明该药在此体系中有作用，不能说明作用经由 C3–CR3。

### 无法核实（需补充材料）

- 每组起始 10 只小鼠的最终去向（死亡、AAV 表达失败、灌注不良）与剔除标准；
- 每个形态学指标的细胞抽样方案（每只小鼠取几张切片、每张几个视野、随机化方式）；
- Imaris Surface 的表面细节参数、阈值与参数敏感性分析；
- GFP⁺ 细胞中 Iba1/NeuN/GFAP 的比例，用以证明 AAV 的细胞类型特异性；
- CR3 敲低在蛋白水平的效率（而非仅 mRNA）与残余 CD11b 表面表达；
- LPS 处理后的体重、摄食量、血清细胞因子与配对喂养对照；
- 共培养体系的血清是否热灭活，上清 C3a 与 C3 片段水平；
- pegcetacoplan 的剂量-效应曲线与单独给药对照；
- 每只小鼠的 TH⁺ 神经元总数与 SNc 体积，用于换算密度；
- qPCR 的参考基因数量与稳定性评估；
- 是否使用 Itgam⁻ᐟ⁻ 或 C3⁻ᐟ⁻ 小鼠作为独立验证。

DeepSeek
