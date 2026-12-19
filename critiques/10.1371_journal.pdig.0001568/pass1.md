# AI 驱动的双任务预测模型：同时分层 NSCLC 免疫治疗的疗效与毒性（*PLOS Digital Health*，2026）
证据基础：全文（*PLOS Digital Health*，2026;5(8):e0001568；DOI: 10.1371/journal.pdig.0001568）

## 第一遍：研究方法与统计

### SMOTE 在划分训练/测试之前执行，测试集被合成样本污染

Methods 写得很清楚："we applied Synthetic Minority Over-sampling Technique (SMOTE)… to balance the dataset before modeling… The dataset was then split into a training and test set through stratified random sampling at a 8:2 ratio"。也就是说，SMOTE 先对全部 333 例（含未来的测试集）合成少数类样本，再划分。合成样本由近邻插值生成，测试集中的少数类点与训练集中的合成点共享邻居信息，训练与测试不再独立；测试集里的"病例"甚至可能不是真实患者。仅此一步，就足以让 irAE 模型的 AUC 偏高，而 irAE 正是本文两个主结局之一。

### 用测试集挑选模型，再用同一个测试集报告性能

CML 部分写"the algorithm with the highest ROC AUC on the test set was selected as the final CML model"；CTDL 部分写"the AUC was evaluated to select the better performed model"；多模态部分同样"based on the assessment of the ROC AUC values, the optimal multimodal prediction model… was termed CDML"。也就是说，12 种机器学习算法、若干深度学习结构与融合方式的最终选择，全部以测试集 AUC 为准，随后又在同一测试集上报告 AUC 与 DeLong 检验。这样得到的 0.85/0.866 是"在测试集上挑出来的最优值"，不是无偏的泛化估计；正确的做法是划分训练/验证/测试三层，或用嵌套交叉验证，测试集只在最后使用一次。

### 事件数太少，0.85 的 AUC 无法稳定

333 例中 Grade ≥3 irAE 只有 38 例（11.4%）；按 8:2 划分，测试集约 67 例、irAE 事件约 8 例。在 8 个阳性事件上估计 AUC，即使 bootstrap 给出 95% CI，区间也会非常宽，且对个别样本极度敏感。作者没有报告测试集的混淆矩阵、敏感度/特异度与 PPV/NPV；在 8 例阳性中，AUC 0.85 与 0.70 可能只差两三个排序。把这样的点估计写成"superior performance"，统计上站不住。

### "Joint AUC" 与单任务 AUC 数值完全相同

Results 写 CDML–DenseNet 的 ICI responder AUC 为 0.866（95% CI 0.819–0.908），Joint AUC 也是 0.866（同一 CI）。两个不同的指标在同一模型上给出完全相同的点估计与区间，概率很低；更可能是把单任务 AUC 误标为 Joint AUC，或 Joint AUC 的定义与计算方式没有交代。Joint AUC/C-index 如何把两个二分类结局合成一个排序指标、是否允许一个任务的高 AUC 抵消另一个任务的低 AUC，Methods 只有一句"we calculated the Joint AUC (C-index) for co-stratifying both irAE and treatment response"，读者无法复算。

### 无法核实（需补充材料）

SMOTE 的具体执行时点与合成样本数；测试集中真实/合成样本的构成；12 种算法的调参空间与交叉验证方案；深度学习的数据增强、早停与轮数；测试集混淆矩阵与敏感度/特异度；Joint AUC 的定义与计算；外部验证集的样本量与用途——正文与可见补充材料未完整提供，本批判无法核实。

DeepSeek
