# ERK3 与 ALY、SFPQ 形成核内复合物加重压力负荷诱导的病理性心脏重构（*Molecular Biomedicine*，2026）
证据基础：全文（*Molecular Biomedicine*，2026;7:177；DOI: 10.1186/s43556-026-00563-9）

## 第三遍：写作、报告规范与可复现性

### 动物实验报告缺 ARRIVE 的核心条目

全文未声明 ARRIVE，也没有清单。随机化完全缺席：TAC 与 sham 如何分配、ES 与 vehicle 如何分配、笼位与批次如何安排，均未交代；盲法只在个别图注中出现"representative"，没有说明超声测量者、组织学评分者是否知晓分组。样本量写"n=6 or 8 or 9"，没有先验效应量与功效计算，也没有剔除标准（TAC 失败、死亡、超声图像质量差）。TAC 模型最关键的严重度指标——收缩期压差或主动脉弓缩窄程度——没有报告；若两组压差不同，EF/FS 的差异可能只是负荷不同。

### 数据可得性自相矛盾

DATA AVAILABILITY 写"Raw metabolomics sequencing are provided in Figshare… Source data are provided with this paper. Raw data will be available upon request." 这里同时出现"已提供""随文提供""可应要求提供"三种状态，读者无法判断哪一类数据真正开放。更关键的是，全文使用了单核 RNA 测序，却没有给 GEO/ENA/SRA 编号，也没有给测序深度、细胞数、聚类与注释参数；这是本文机制推断的重要一环，却完全不可复核。代谢组学数据放在 Figshare 也令人困惑——文中并未以代谢组学为主要方法，读者不知道这批数据对应哪些图。

### 统计描述不足三行

Statistical analysis 只有"mean±SEM、GraphPad Prism 9、P<0.05"三句，没有说明两组用 t 检验、多组用 ANOVA、是否做正态性/方差齐性检验、是否校正多重比较。全文至少十几个终点，n=3 的体外实验与 n=6–9 的体内实验混用，未校正的 P 值在这种情况下很容易出现假阳性。图注也只给部分 n 与检验方法，Figure 5/6 的 ES 实验没有给每组 n。对一篇以"机制"为核心的论文，统计描述的颗粒度应与实验数量匹配。

### 化合物名称、剂量与对照的细节

ES 体内剂量写 20 mg/kg/d，给药途径在同一段中出现"intraperitoneal"与未说明的混用；vehicle 成分、给药体积、给药起止时间与 TAC 的时间关系没有完整交代。NLRP3 抑制剂在正文出现"SRI-3730"与"SRI-37330"两种写法（第 12 页与 Methods），读者无法确认是同一化合物还是笔误。虚拟筛选部分只写"Drug Repurposing Compound Library"与"specific selection criteria"，没有给库的规模、打分函数、阈值、候选数量与最终选择 ES/inaxaplin 的理由；inaxaplin 的后续验证数据在正文也未见，属于"选了但没报"。

### 图像与抗体验证

全文以 Western 代表性条带为主要证据，没有提供未裁剪原图、没有给抗体货号与稀释比（部分在补充材料），也没有说明 105/62 kDa 双条带如何定量（是否分别归一化到 Lamin B/GAPDH）。核质分离的纯度标记只在 Methods 中一笔带过，若胞质蛋白污染核组分，n-ERK3 的升高可能被高估。ES 处理降低 ALY 蛋白的图（Fig. 5c,d）没有给降解途径（自噬/蛋白酶体）与时间过程，读者无法判断这是"抑制"还是"降解"。

### 结论措辞与证据层级

摘要把 ES 称为"a novel inhibitor of the ALY-ERK3 signaling pathway"与"a promising therapeutic candidate"，但体内只有单一剂量、单一模型、4 周终点，没有 PK/PD、没有安全性、没有 ER 通路对照；体外 CETSA 只能证明结合，不能证明抑制机制。更合适的表述是"ES 在体外结合 ALY 并减轻 Ang II 诱导的肥厚标志物，在 TAC 小鼠中短期给药可减轻重构；其体内靶点与激素效应尚待区分"。题目中的"forms a nuclear complex… to exacerbate"也应降级为"is associated with"或"contributes to"，直到结合界面突变体实验完成。

### 无法核实（需补充材料）

ARRIVE 清单；TAC 压差与分组随机化；超声/病理盲法；snRNA-seq 数据编号与参数；代谢组学 Figshare 数据与图表的对应；抗体货号与未裁剪原图；ES 的 vehicle、PK、ER 对照；SRI-3730/37330 的正确名称；inaxaplin 的验证数据；动物伦理批准号——正文与可见补充材料未完整提供，本批判无法核实。

DeepSeek
