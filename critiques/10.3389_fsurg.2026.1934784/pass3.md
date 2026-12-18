# 低位直肠癌术后吻合口漏的早期预测：临床因素与生物标志物结合的多中心机器学习模型开发与外部验证（Multicenter development and external validation of machine learning models for early postoperative prediction of anastomotic leakage after low rectal cancer surgery）

*Frontiers in Surgery*，2026 年（13:1934784）

证据基础：全文

## 未声明 TRIPOD，模型无法移交

全文未出现 TRIPOD 或 TRIPOD+AI 字样，未附清单，也未给出可移交的模型表达：RBF 核 SVM 没有可读方程，作者只提供 C=10、gamma=0.01 与九变量清单，未提供模型文件、系数、截距或预测公式，未提供任何代码。临床单位若想按文中描述复现一个预测，只能在自建数据上重训，而那已不是"外部验证"。对一篇以"可临床转化"为目标的论文，这是最实质的可复现性缺口。

## 数据可得性与"原始数据"表述不符

Data availability 写"included in the article/Supplementary Material"，补充材料仅一项"SUPPLEMENTARY TABLE S1 Raw data"，无公开仓库、无访问条件、无去标识化说明。影像与实验室数据涉及患者隐私，完全可以给出受控访问流程；仅以"可向通讯作者索取"或"已在补充材料"含混处理，会使外部复核无法进行。

## 内部数字自相矛盾

结果"External validation"节第 2 段称"closely mirrored that observed in the internal test cohort (AUC = 0.939)"，而前文与表 3 给出的内测试 AUC 为 0.946。同一模型、同一队列出现两个数值，文中未作说明。表 3 的错行更严重：XGBoost 训练集 accuracy 标为 0.546、MLP 训练集 F1 标为 0.421、SVM 训练集 Kappa 标为 0.524，与各自 AUC 明显不匹配，读者几乎无法逐格核对；这类排版错误直接影响对结果的可信度判断。

## 图注、术语与体例

图 5 标题写作"Svm model"，大小写失范；图 5B 被描述为"KS statistic curve indicating optimal classification threshold"，而正文明确该切点并非最优阈值而是描述性操作点，图注与正文口径相反。图 8 称四位患者为"randomly selected"，未给抽样方式与病例编号，无法核对。表 1 与表 2 的脚注均列出"CA125"，而全文变量中并无 CA125，属模板残留。表 1 把"Adjuvant Chemotherapy/Radiotherapy"列为基线变量，方法正文与表 2 却称"neoadjuvant"，若确为术后辅助治疗，则其为结局后变量。

## 一个需要回查的分布异常

表 1 报告女性 1053 例（62.94%），内部 66.02%、外部 59.52%，而直肠癌手术人群通常男性居多。这一分布不必然错误（不同地区、不同纳入标准均可造成偏移），但与常见流行病学特征相差较大，且与"低位直肠癌、TME"这一人群设定不太协调，建议核对原始数据的性别编码。同样，年龄仅以"<65／≥65"二分呈现，无法评估年龄的连续效应。

## 缺失值与样本量的报告缺项

方法给出了缺失处理规则，却未报告实际缺失结构：每个变量缺失多少、多少人被插补、哪些变量因>15% 被剔除。样本量段落只给"20 个候选、需 200 事件"的推算，未按 TRIPOD 建议报告最终模型所需的最小样本量，也未解释为何实际候选池远大于 20。

## 值得肯定的报告细节

应指出，本文在若干处达到较高水准：landmark 时点的明确定义与"AL 在 landmark 前已确诊者剔除"的规则；外部验证前锁定模型、"no retraining or parameter tuning"的声明；对 SHAP 的免责说明（"SHAP therefore cannot remove confounding"）；以及把决策曲线的解释范围限定在 5%–30% 并说明超出范围不作为效用证据（讨论末段）。这些写法说明作者清楚方法边界，缺陷更多集中在可复现性与内部一致性，而非概念层面。

## 伦理与基金

伦理部分列出六家医院但仅给三个批号（KY22085、Lunshen 2022 Ke 158、IEC-AF/17-1.1），另三院批号缺失，无法核实；Ethics statement 称"Tengzhou People's Hospital"，方法称"Tengzhou Central People's Hospital"，名称不一致。基金声明为无资助，与文末"declared that financial support was not received"一致。

DeepSeek
