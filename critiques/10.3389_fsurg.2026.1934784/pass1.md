# 低位直肠癌术后吻合口漏的早期预测：临床因素与生物标志物结合的多中心机器学习模型开发与外部验证（Multicenter development and external validation of machine learning models for early postoperative prediction of anastomotic leakage after low rectal cancer surgery）

*Frontiers in Surgery*，2026 年（13:1934784）

证据基础：全文

## 样本量与事件数：三套口径并存

结果首段的样本量论证称：按 20 个候选预测因子、EPV≥10 需至少 200 例事件，按约 10% 发生率推算约需 2000 例（结果"Sample size calculation"段）。实际纳入 1673 例、事件 163 例（9.74%），作者随即以"最终模型 9 个变量、EPV≈18"自证充分。但开发只用了内集 880 例中 70% 的训练集（616 例、70 例事件），讨论局限第 2 条自陈"训练集约 7.8 EPV"。同一篇论文中 EPV 出现 18 与 7.8 两个数值，前者按全部 163 事件、后者按训练集 70 事件计算；而表 1 实际列出 40 余个候选变量，若按候选池计，EPV 低于 2。三套口径中，只有最不利的一套对应真实建模过程。

## 特征选择是否在划分之前完成

方法"Model development"节写"After feature selection was completed, all subsequent steps…were performed exclusively within the training set"，即筛选先于训练／测试划分；而"Evaluation of feature-selection stability"节又称稳定性评估"assessed within the training set only"。两句并置说明：主特征选择很可能在全部 880 例上完成，内测试集参与了变量筛选，随后又被当作独立评价集报告 AUC。这会系统性抬高测试集表现，而作者未在局限中讨论。

## 筛选链条与筛选-建模不一致

流程为：单因素 P<0.05 → 逐步多因素 → 五种算法各取 top-10 求交集 → 再与 13 个多因素独立因子求交集（方法"Feature selection"节）。多个数据驱动步骤串联且未嵌套，乐观偏倚无法估计。另有一处函数形式错配：SVM 的变量重要性"derived from the absolute magnitude of coefficients within a linear kernel–based classifier"（方法同节第 4 段），而最终 SVM 采用 RBF 核（C=10，gamma=0.01），筛选所用模型与最终模型并非同一函数空间。

## 缺失值：规则清楚、执行不可核

方法"Missing data handling"节规定：<5% 完全病例分析、5%–15% 用 MICE（5 个数据集、10 次迭代、纳入结局）、>15% 剔除变量。规则本身可接受，但全文未给出任何变量的实际缺失率、被插补的人数、被剔除的变量名单；逐变量完全病例意味着不同变量来自不同子样本，最终建模样本量无法确定。补充表 S1 标为"Raw data"，正文亦未说明其内容。

## 校准与判别：只报 Brier，不报斜率截距

判别方面报告了训练、验证与外部三套 AUC（表 3、图 6A），外部 SVM 为 0.935（95%CI 0.912–0.958）。校准方面仅报 Brier（SVM 0.055）与"平均绝对误差 0.034"（图 3C、6B），未报校准斜率与截距；讨论第 2 段却写"calibration slope close to 1"，该数值全文未出现。考虑到外部事件率 7.95% 明显低于内部 11.36%（P=0.019），若未做再校准，整体校准截距应偏离 0，与"误差仅 0.034"的近乎完美描述存在张力，需回查原始图。

## 阈值、检验与多重性

混淆矩阵所用的切点来自 KS 统计量最大值 0.756、对应概率 0.084（结果"Assessment of discrimination"末段），作者承认其为描述性、非预设、未外部验证，但敏感度 86.67%、特异度 88.46%、NPV 98.10% 全部基于该切点。模型间 AUC 差异未做 DeLong 或 bootstrap 检验，"SVM 最优"仅凭点估计排序。多因素 OR 出现高血压 7.881（3.266–20.441）、BMI≥25 6.064（2.420–16.171）等极端值，提示稀疏数据或准分离，未见 Firth 校正或拟合优度检验。

DeepSeek
