# 肺癌多 ancestry、多性状多基因风险评分的开发与验证（*Nature Communications*，2026）
证据基础：全文（*Nature Communications*，2026;17:8055；DOI: 10.1038/s41467-026-74964-3）

## 第三遍：写作、报告规范与可复现性

### 多 ancestry 的"多"在权重层面并不成立

PRSMA 用 PRS-CSx 整合了多 ancestry 的汇总统计，这部分是真多 ancestry；但 PRSMT 的 32 个跨性状 PRS 中，至少哮喘（PGS001782）、COPD（PGS001783）、IPF（PGS001791）只有欧洲来源的权重，作者把它们直接应用到亚洲与非洲个体上，再用 CatBoost 学一个按 ancestry 分开的整合模型。也就是说，"多性状"部分在权重层面仍是欧洲单ancestry，只是把同一套欧洲权重喂给了不同人群。全文没有说明这些 PGS 在非欧洲人群中的转移性能，也没有为它们构建 ancestry-specific 权重；这会使 PRSMT 在非洲人群中的增益（本次最大的 AUC 提升恰在非洲）部分来自过拟合或人群特异的校准，而非真实的跨性状遗传结构。

### 祖先的定义方式没有交代

12 个队列的 ancestry 是如何确定的？AoU 用 genetically inferred ancestry（Methods 提到 ACAF 与 ancestry subpopulation），OncoArray、TRICL、PLCO、FLCCA、NCI 是自我报告、基因推断还是两者结合？混合人群（admixed）如何归类？这些信息决定了"欧洲/亚洲/非洲"三组的可比性，也决定了本文"改善代表性不足人群"的结论是否成立。全文只在 AoU 处提到 genetic ancestry，其他队列一笔带过；对一篇以 ancestry 公平性为核心卖点的论文，这是报告层面的硬缺口。

### 元分析的异质性与稳健性未报告

九队列随机效应元分析给出 87 个位点与 λ=0.952，但没有 I²、τ²、逐 ancestry 的 λ、leave-one-out 分析或按队列的效应一致性。λ=0.952 是全体合并后的值，不能排除某一 ancestry 内部的膨胀或衰减；两位点被称作"未报道的细胞遗传带"，但"未报道"依赖哪个数据库、检索到哪一天，文中没有给。对新位点，既无独立复制队列，也无 eQTL/功能注释，只有"conditional P<5×10⁻⁸"这一统计标准。

### 判别度报告不完整

正文给出大量 AUC 点估计，却极少给 95% CI（Fig. 3 有误差棒，正文数字没有）；PRSMA 与 PRSMAMT 的比较没有 DeLong P 值，只有"consistently higher"的描述；32 个 PRS 的比较用平均排名与符号秩检验，未说明多重性校正。校准完全缺席：没有校准斜率、截距、O:E 比，也没有按 ancestry 分层的校准图。对一个准备进入筛查路径的风险评分，判别度与校准必须同时报告，否则无法判断"高风险"阈值在不同人群中是否意味相同的绝对风险。

### 数据与代码共享是本稿的亮点，但仍有缺口

优点很明确：GWAS 汇总统计与部分权重放在 GitHub，代码在 GitHub 与 Zenodo 有 DOI，源数据在 Zenodo，部分跨性状权重有 PGS Catalog accession，伦理批号逐队列列出。不足在于：PRSMAMT 的最终模型（CatBoost 参数、特征顺序、标准化方式）只给"Supplementary Data 10"，没有可执行的模型对象；UKB 的样本重叠处理没有写进数据可得性说明；AoU 的 access 版本（v7）与 Cloud 环境未说明，第三方难以复现同一批个体。以 Nature Communications 的标准，这份共享已属上乘，但"能拿到数据"与"能重建评分"之间还差一个模型卡。

### 摘要与正文的表述精度

摘要有三处需要收紧：其一，"identifies approximately 10% additional lung cancer cases"未说明这是重分类比例、未给绝对人数与置信区间；其二，"12.64-fold higher cumulative risk"未说明参照组是"双低"、也未说明这是联合分层而非 PRS 的独立效应；其三，"superior discriminability in European, Asian, and African populations"与正文"非洲组排名 22/12、差异不显著"直接冲突。术语上 multiancestry 与 multi-ancestry 混用，ancestry 与 race 偶尔互换，前者是遗传概念、后者是社会类别，在公平性讨论中不能混用。

### 无法核实（需补充材料）

各队列 ancestry 的判定方法；跨性状 PGS 在非欧洲人群的转移性能；元分析的 I²、τ²、leave-one-out；新位点的数据库检索日期与独立复制；PRSMAMT 的校准指标；UKB 重叠样本的处理；CatBoost 模型对象与特征清单；10% 增益的绝对人数——正文与可见补充材料未完整提供，本批判无法核实。

DeepSeek
