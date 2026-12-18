# PSMA PET 与多参数 MRI 影像组学预测前列腺癌 Gleason 评分：一项多中心研究（Development and validation of PSMA PET and multiparametric MRI radiomics to predict Gleason score in prostate cancer: a multicenter study）

*Frontiers in Oncology*，2026 年（16:1991646）

证据基础：全文

## 未声明报告规范，缺关键表格

全文未出现 TRIPOD、CLEAR 或 METRICS 字样，未附清单，也未给影像组学质量评分。按这些规范核对，最实质的缺项是"所选特征清单"：结果 3.2 节只给出"13 个 PET、13 个 T2WI、20 个 ADC 特征"，图 3 为 LASSO 路径图与放射状条形图，没有任何一个特征的名称、所属特征类（一阶／形状／纹理／小波／LoG）或 LASSO 系数。缺少这一张表，模型无法被任何人重新拟合。

## 流程图与正文数字脱节

图 1 为患者筛选流程图，但正文 3.1 节只给出三家中心的最终例数（186、21、20），未复述各排除标准分别排除了多少例。方法 2.1 节列出三条纳入与三条排除标准，读者无法知道"缺少 MRI""图像质量差""间隔超过 2 周"各占多少。对一项以多中心可推广性为卖点的研究，选择过程的可核查性直接影响结论强度。

## 术语与单位不统一

同一个三序列融合模型在文中先后被称"dual-modal fusion pipeline""full dual-modal fusion model""PET/T2WI/ADC"，而"dual-sequence MRI"专指 T2WI+ADC；三序列被称为 dual-modal 容易让读者误以为是两种模态而非三个序列。ADC、SUV 与 bin width 均未标注单位，而 bin width 0.25 的量纲问题正源于此。方法 2.4 节写"30 repeated cross-validations"，结果 3.3 节写"30 repeated 5-fold cross-validations"，两处表述不一致。

## 表格规范，图件信息不足

表 2 与表 3 是本批论文中制作较规范的两张表：五个模型 × 四项指标，均附 95%CI，并标注 CI 的计算方法（AUC 用 bootstrap，率用 Clopper–Pearson）。相较之下，图 4（箱线图）与图 5（热图）未标 n 与统计检验，也未见模型间比较结果；图 6 的 ROC 曲线未标各曲线 AUC 与例数。

## 内部测试集出现端点值未作讨论

表 2 中 T2WI 的敏感度为 1.000（95%CI 0.782–1.000）、ADC 的特异度为 1.000（0.846–1.000）。在内测试集仅 37 例的规模下，出现 1.000 的点估计通常意味着阈值被推到某一端，或阳性／阴性例数极少。正文未讨论这一现象，也未说明各模型的分类阈值，读者无法判断这些端点值是否只是阈值选择的产物。

## 伦理与基金的表述

伦理声明列出三家医院的伦理委员会（淮安市第一人民医院、南京市第一医院、泰州市人民医院），并称所有患者提供书面知情同意（方法 2.1 节与 Ethics statement 一致）。对 2020–2023 年的回顾性队列，书面知情同意较为少见，需核对是否为就诊时签署的通用科研同意。基金两项（医院创新重点人才项目 ZC202208、国家科技重大专项 2024ZD0524000）齐备，利益冲突声明为无。

## 可复现性的清单式评价

做得好的部分：软件与版本齐全（3D Slicer 5.2.0、PyRadiomics 3.0.1、Python 3.9.13、R 4.3.1）；配准与分割流程、ICC 模型（ICC[3.1]，取 95%CI 下限>0.750）写得具体；外部验证"锁定后一次性评价"的声明明确；局限部分列出四条（回顾性设计、外部样本过小、PET/CT 与 PET/MR 及示踪剂异质、手动分割的主观性），并在其中承认未做批次校正与示踪剂分层，态度诚实。

不足的部分：原始数据仅"可向通讯作者索取"，无受控访问流程；无特征清单、无 LASSO 系数、无模型文件、无代码；未给出各中心病例的纳入起止月份（仅写"2020 年 12 月至 2023 年 5 月"，未说明是否三中心一致）；未报告扫描仪软件版本与重建算法的变更。

## 语言与语气

讨论中"promising""high and stable predictive ability""clinical robustness and transferability"等评价性短语密度偏高，而支撑它们的多为 0.01–0.04 的 AUC 差值。与此同时，局限部分又写出"should not be read as generalizability across all vendors, protocols, or tracers"这样的强限定。前后语气不一致，会让只读摘要与讨论前段的读者得到过于乐观的印象；建议把"superior/robust"类表述统一改为"在本次设定的采集条件下观察到"。

DeepSeek
