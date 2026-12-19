# 靶向 Mcl1 向宫颈癌有效递送基因组编辑器的治疗研究（*Cancer Gene Therapy*，2026）
证据基础：全文（*Cancer Gene Therapy*，2026;33:378–389；DOI: 10.1038/s41417-025-00958-w）

## 第一遍：研究方法与统计

### 超速离心条件与所引 Théry 方案不符，囊泡纯度无法判定

方法写"isolate the EVs according to Thery's protocol as below: (1) 300 g for 20 min; (2) 10,000 g for 30 min; and (3) 12,500 g for 75 min"，末步再经 0.22 μm 滤膜。Théry 方案的关键一步是 100,000×g 离心 70 分钟，12,500×g 只能沉淀较大的膜碎片、蛋白聚集体与凋亡小体。全文没有密度梯度或亲和纯化，没有颗粒数与蛋白量的比值，没有 CD9/CD63/CD81 三个四跨膜蛋白（只测了 CD63、Alix、Tsg101），也没有阴性标志物（如 Calnexin）来排除细胞器污染。因此图 2C 的 Western 只能说明"沉淀里有 EV 标志物"，不能说明"制剂是 EV"。

### 粒径报 30–1000 nm，与引言自述的 30–150 nm 冲突

图 2B 的 NTA 结果写"The sizes of artificial EVsRNP ranged from 30 nm to 1000 nm"。引言把 EVs 定义为"typically range in diameter from 30 nm to 150 nm"，同一篇论文里两个尺度并存：1000 nm 的颗粒已超出小 EV 范畴，属微囊泡或聚集体。文中没有给出粒径分布的众数、均值、以及大于 200 nm 颗粒的占比，也没有对这批大颗粒做功能归因。若大部分蛋白与核酸落在聚集体中，后续"每囊泡递送 Cas9"的说法就失去计量基础。

### 载入量从未定量，PhoCl 的光解释放步骤在治疗用囊泡上未见执行

"Lamp2b-PhoCl-Cas9"的设计意图是：Cas9 以融合蛋白形式经 Lamp2b 分选进入 EV，再由 405 nm 紫光切断 PhoCl 释放游离 RNP。方法只在质粒构建段描述这一机制，结果段所有体内外治疗实验均未提及对 EV 施加 405 nm 光照；若未光照，Cas9 仍通过 PhoCl 锚定在囊泡膜内侧（甚至部分朝向膜外），"递送 RNP"实际上变成"递送膜锚定蛋白"。同时，全文没有测每个囊泡装载多少个 Cas9 分子（无标准曲线、无定量 ELISA、无质谱），也没有比较光照与不光照两组在编辑效率上的差异。

### 编辑效率只有 Sanger 峰图，没有 indel 百分比

图 4D、图 5F 以"Sanger sequencing results of the Indels"呈现编辑，正文表述为"could lead to significant indels"与"approximately 10% of tumor cells showed indel formation"。没有 TIDE/ICE 定量、没有扩增子深度测序、没有给出 indel 比例、没有说明测了几个克隆或几次独立实验。Sanger 对混合群体的 indel 检出下限通常在 15%–20%，低于此的编辑会被判为"无 indel"；这直接影响图 7B"肝、肾、PBMC、骨髓未检出 indel"这一安全性结论的解释力——它可能反映编辑确实受限，也可能只是检测灵敏度不足。

### 动物实验的样本量与给药天数在正文与方法间不一致

体内治疗为三组、每组 N=4，尾静脉注射 1×10^11 颗粒/只。结果段写"every 3 days and for six times totally"（即 18 天），方法段写"per 3 days in totally 21 days"，两次给药的次数与观察期不同。方法另称"nude mice were divided as 3 groups (N = 4) with a blinded method"，只说明分组时盲法，未说明随机化方式、未说明剔除标准、未说明肿瘤体积上限与人道终点。统计段声称"Sample sizes for each experiment were determined based on power calculations"，但没有任何效应量或功效数值，n=4 的荷瘤实验无法检出中等以下的疗效差异。

### 统计方法与数据结构不匹配，且把技术重复写成生物学重复

所有两组比较都用"two-tailed unpaired t-test, assuming equal variance"，包括肿瘤生长曲线（图 5B）这类重复测量数据，正确做法是两因素重复测量方差分析或混合模型。图 2D 与图 3E、3F 的图注写"n = 4"又写"experiment was repeated three times"，未说明 4 是复孔还是独立制备的 EV 批次；若为复孔，则 n=4 是技术重复，不能用于组间推断。全文对迁移、活力、凋亡、荧光素酶等多个终点分别做检验，没有多重比较校正。

### 体外只用一个剂量、一个时间点，缺 dCas9 与游离 RNP 对照

图 4 的处理条件是"4*10^6 particles/well in 24-well-plate for 72 h"，单一剂量，没有 0.5、1、2、4×10^6 的剂量-反应，因此无法判断编辑与表型是否随载量单调变化。对照组为 PBS 与 EVsRNP(Cas9-sgGFP)，这两个对照能排除"EV 本身"与"非靶向 sgRNA"的效应，但排不掉"Cas9 蛋白本身的毒性"与"RNP 进入细胞但未编辑"两种情形；缺催化失活 dCas9-sgMcl1（同量递送、无切割）与等量游离 Cas9 RNP 两个对照，因果链在"编辑→凋亡"这一步没有被隔离。

### 靶向模块与治疗实验脱节，"HER2+ HeLa"来源不明

图 6 用链霉亲和素-Lamp2b 与生物素化抗 HER2 抗体构建 anti-HER2 EVsGFP，在"Her2+ HeLa cells"与"HeLa cells"上比较摄取。HeLa 并非 HER2 扩增细胞株，"Her2+ HeLa"如何构建（转染 HER2 表达质粒？外源加 HER2 蛋白？）全文未写，也没有 HER2 表达的验证图；两组细胞的 HER2 水平差异因此无法确认。更关键的是，图 5 的体内治疗用的是未修饰的 EVsRNP，抗 HER2 靶向模块从未进入疗效实验，标题中的"targeting Mcl1"与"靶向递送"在数据上是两件事。

### 无法核实（需补充材料）

- EV 制备的颗粒/蛋白比值与密度梯度纯度数据；
- 粒径分布众数、均值与 >200 nm 颗粒占比；
- 每囊泡 Cas9 装载量的定量；
- 405 nm 光照是否施加、光照参数与未光照对照；
- sgMcl1 的靶序列、PAM 与所在外显子；
- indel 的定量方法与百分比；
- 给药次数（6 次或 21 天）与观察期的真实设置；
- 每组 4 只的样本量依据与随机化方式；
- 肿瘤体积上限、人道终点与剔除标准；
- "Her2+ HeLa"的构建方法与 HER2 表达验证；
- dCas9 与游离 RNP 对照的结果；
- 各图 n=4 是复孔还是独立 EV 批次。

DeepSeek
