# CR3 依赖的小胶质细胞突触清除在系统性炎症中驱动帕金森病进程（*Cell Death & Disease*，2026）
证据基础：全文（*Cell Death & Disease*，2026;17:319；DOI: 10.1038/s41419-026-08557-9）

## 第三遍：写作、报告规范与可复现性

### "CR3 只在小胶质细胞表达"是一句可被直接否证的话

正文写"CR3 receptors, which are exclusively expressed on microglia"。CR3 即 CD11b/CD18（αMβ2），在外周中性粒细胞、单核巨噬细胞、NK 细胞、树突状细胞上高表达，在中枢也表达于血管周巨噬细胞与部分边界相关巨噬细胞。这句话出现在论证 C3–CR3 通路的关键位置，用来排除其他细胞参与，而它本身不成立。作者实际依赖的是"脑内小胶质细胞是主要表达者"这一较弱命题，措辞应相应修改；否则读者会以为外周髓系细胞被排除，而本文使用的腹腔 LPS 恰恰首先作用于外周髓系细胞。

### 同一批小鼠的体重量级与年龄不匹配

动物段写"C57BL/6J mice (20 ± 2 g)"，模型段与 AAV 段都写"male, 3 months old"。三月龄雄性 C57BL/6J 的常规体重在 25–30 g，20 ± 2 g 更接近 6–8 周龄。体重与年龄中至少有一个写错，而体重是判断动物状态、剂量换算与福利评估的基础指标。同一段的温度写作"25 °C ± 2 °C"，高于该品系常规饲养的 20–24 ℃，也未说明是否与热中性相关。

### 冰冻切片被按石蜡切片的流程"脱蜡"

组织处理段写"Frozen 20 or 30 μm brain sections were sliced"，免疫组化段却写"Midbrain sections deparaffinized with 3% H2O2 for 30 minutes"。3% H2O2 的作用是灭活内源性过氧化物酶，与脱蜡无关；冰冻切片本身也无石蜡可脱。同一节里"blocked by 5% BSA in PBS containing 0.03% Triton X-100"与后文"immunofluorescence staining was performed as previously described [60]"两套流程并存，读者无法判断 TH 染色到底用的是冰冻切片还是石蜡切片，而这直接影响抗原修复与计数结果。

### 图注里的动物数在同一张图内就不统一

图 2A/B 的 Iba1 荧光定量写"n = 6 mice"，同一张图的 2G–J 吞噬定量写"n = 139 cells from 12 mice, 4 mice per group"，2C/D 的 CD68 免疫印迹写"n = 4 mice"，2E/F 写"n = 5 mice"。四个面板四种样本量，均未说明为何不同。图 1 同样是 4、6、5 三种。方法段的统计小节只笼统写"four to six mice"，未给每个终点的实际样本量依据。这一层不一致使读者无法判断"每组 10 只"的分配与实际分析之间的关系。

### 关键验证被推到补充图，正文的引用与内容对不上

正文用"Supplementary Fig. 5A, B"支撑"CR3 缺失降低 C1q 与 C3 转录"，用"Supplementary Fig. 7C–H"支撑 AAV 敲低效率，但正文没有任何一句说明这些补充图用的是 qPCR 还是免疫染色、每组几只动物。补充图 2 的引述方式是"the levels of pro-inflammatory markers … were performed using transcriptome analysis"，而图注与数据形态显示更可能是 qPCR（n = 4 mice，单个基因柱状图）。若确实是转录组，必须给测序平台、比对流程与数据登录号；若是 qPCR，应改称 qPCR 并列出引物。

### 参考文献 59 是一条更正通知，被当作共培养方法的出处

方法写"Microglia and VM neuron cocultures were established as described [59]"，而文献 59 的条目是"Correction To: Neuronal NR4A1 deficiency drives complement-coordinated synaptic stripping by microglia in a mouse model of lupus. Signal Transduct Target Ther. 2022;7:328"。更正通知不含方法细节，不能作为实验流程的来源。同类的引用错配还有：用文献 29 支撑"C3 knockout is known to be protective"（该文为小胶质细胞补体-吞噬体通路的研究），以及用文献 64 支撑 Sholl 分析（该文主题为 P2Y12 与突触可塑性）。

### 数据可得性只有一句"按需索取"，没有任何登录号

DATA AVAILABILITY 全文为"The data and materials used in this research are available upon request from the corresponding author"。本文虽未产生新的测序数据（若补充图 2 确为 qPCR），但涉及 AAV 质粒/病毒、siRNA 序列与全套原始图像；按需索取既无托管机构，也无响应时限。AAV 滴度写作"1*10^12"，缺单位（vg/mL 或 vg/只），使其他实验室无法复现注射剂量。

### 伦理披露只有一个批号，ARRIVE 条目一项未出现

ETHICS APPROVAL 与动物段均只给 IACUC-2205069，未提人道终点、福利评分、镇痛、麻醉（异氟烷浓度未写，仅"2–3%"出现在别处不适用）、垂死前处理与实施人员资质。全文未提 ARRIVE，也未给随机化的具体方法（只写"randomly divided"、"randomly assigned"）；盲法只在免疫组化、免疫荧光与形态学分析三处声明，免疫印迹与 qPCR 未盲。版权行的"© The Author(s) 2026, modified publication 2026"也未说明"modified"指什么，读者无法判断这是否为修订版。

### 数据、材料与伦理披露

可复现性的正面之处在于：TH 计数使用 Stereo Investigator 做了立体学估计，免疫荧光与形态学分析声明了盲法，图注普遍给出检验名称、n 与误差棒含义（mean ± SEM），AAV 坐标（AP −3.0、ML ±1.3、DV −4.2 mm）与注射速度写得可直接照做。不足在于三点：其一，无任何数据或代码存放地址，也无 AAV 与 siRNA 的获取渠道；其二，动物实验的随机化、盲法、样本量与排除标准四项 ARRIVE 核心条目或缺或含糊，而全文的因果主张完全建立在这批动物上；其三，人源材料虽未涉及，但并未说明为何选择雄性单一性别，而帕金森病在人类中的性别比是本文外推时必须交代的边界条件。

### 无法核实（需补充材料）

- 3 月龄小鼠的实际体重分布与饲养温度设定；
- TH 免疫组化所用切片类型（冰冻或石蜡）与抗原修复方式；
- 每组 10 只小鼠在各个终点的实际取材数与损耗；
- 补充图 2 的检测方法（转录组还是 qPCR）及其引物或登录号；
- 补充图 5、7 的样本量与统计方法；
- AAV 滴度单位、每侧注射体积与病毒批号；
- 随机化的具体实现方式与实施盲法的人员分工；
- 是否设置假手术（PBS 微注射）与 AAV-NC 的双重对照；
- 文献 29、59、64 与所支撑论断的对应关系；
- "modified publication"所指的版本变更内容；
- 原始图像与 Imaris 参数文件的存放位置。

DeepSeek
