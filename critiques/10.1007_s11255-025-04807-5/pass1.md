# 可解释机器学习模型用于心脏手术后急性肾损伤的早期预测（*International Urology and Nephrology*，2026）
证据基础：全文（*International Urology and Nephrology*，2026;58:1499–1509；DOI: 10.1007/s11255-025-04807-5）

## 第一遍：研究方法与统计

### 训练集 AUC 99.64% 与验证集 84.98% 之间的 14.7 个百分点

表 3 的训练集一栏：RF 99.64%（99.47–99.78）、ENS 97.97%、GBDT 96.01%、XGBoost 95.42%，而同一批模型在内部验证集是 84.98%、85.61%、85.42%、85.26%。随机森林在训练集上几乎完美，落到验证集掉 14.7 个百分点，这是过拟合的教科书式表现，而作者未做任何讨论。原因之一写在方法里："we applied the Synthetic Minority Oversampling Technique (SMOTE) to the training set to achieve a 1:1 ratio"。SMOTE 在训练集内生成合成样本，树模型会把合成点当作真实观测记住，训练集指标因此失去意义；更严重的是，用 SMOTE 平衡后的数据训练、再在原始比例上评估，输出概率不再对应真实风险，校准曲线的前提已被破坏。

### 清洗与插补在划分之前做，泄漏无法排除

方法写"Outliers, defined as values exceeding three standard deviations from the mean, were removed based on clinical judgement"，以及"Variables with more than 10% missing values were excluded, with remaining missing values imputed using the missForest algorithm"。这两步发生在划分训练/验证集之前还是之后，文中没有交代。若在全样本上执行，验证集的分布信息已经进入训练过程，内部验证的 0.85 会被系统性高估。以 3 个标准差剔除"离群值"在临床上尤其危险：术后肌酐骤升、输血量极大、CPB 时间极长的病例正是结局最确定的那部分，把它们删掉等于削掉信号最强的尾部。

### 随机 70/30 划分，而不是按时间划分

数据跨 2016 年 6 月至 2023 年 1 月，共 2277 例，随机分成 1593 与 684。这七年里，心脏外科的输血阈值、CPB 管理、KDIGO 肌酐监测频率都在变化，随机划分会让同一时期的病例同时出现在两侧，得到的是"同期内插"的精度，不是"向未来预测"的精度。对一款声称能在"手术结束时"给出风险的工具，按手术年份做时间切分是更合适的验证方式；文中未做，也未讨论这一选择的影响。

### 集成模型的定义在两处不同

方法段写"The ENS was defined as an integrated model combining GBDT, XGBoost, and RF"；结果段写"The ensemble model integrated RF, GBDT and LR"。前者含 XGBoost 不含 LR，后者含 LR 不含 XGBoost。集成方式（投票、加权平均、stacking）、权重如何确定、是否在验证集上调权，全部缺失。ENS 的 AUC 0.856 与 GBDT 的 0.854 相差 0.002，两者的置信区间（83.30–87.81 与 83.20–87.64）几乎完全重叠，文中没有任何模型间比较的统计检验，却写"achieved the highest AUC, indicating superior discrimination"。

### 同一个验证集给出三套准确率

正文"Confusion matrix analysis"一段写"overall accuracy was 87.3% for random forest, 83.7% for XGBoost, 83.7% for the ensemble model, 81.2% for logistic regression, 80.4% for gradient boosting decision tree, and 78.2% for support vector machine"，并称"in the validation set"。表 3 内部验证集的准确率是 RF 78.36%、XGB 77.05%、ENS 77.49%、LR 73.54%、GBDT 77.05%、SVM 74.27%；表 4 外部队列的准确率是 RF 86.88%、XGB 85.35%、ENS 86.37%、LR 89.69%、GBDT 81.52%、SVM 76.83%。三套数字互不吻合，且正文那套既不同于内部验证也不同于外部验证。图 6 的图注只说"in the validation set"，无法据此判断是哪一个。

### 逻辑回归在外部队列给出 100% 敏感度

表 4 的 LR 一行：敏感度 100.00%（100.00–100.00），PPV 100.00%，特异度 21.43%，准确率 89.69%。这意味着模型在外部队列把所有人都判为 AKI。这样一个退化分类器与"favorable AUCs"并列在表中，作者未作任何说明，反而用"SVM achieving the highest AUC of 0.847"作为外部队列的最佳结果。在同一张表里，SVM 的 AUC 置信区间上限写作 91.92，与表 3 训练集 SVM 的上限完全相同，疑为复制错误。

### 无法核实（需补充材料）

- 离群值剔除、缺失变量筛选与 missForest 插补发生在划分之前还是之后；
- Lasso 的 10 折交叉验证在哪个数据集上运行；
- 六个模型的超参数、随机种子与调参方式；
- 集成模型的组合方式与权重；
- 每位患者是否接受过多次心脏手术、如何处理重复观测；
- 训练集指标是否在 SMOTE 合成数据上计算；
- 图 6 的混淆矩阵对应内部还是外部验证；
- 内部验证集是否参与过任何模型选择；
- 样本量与事件数是否做过 EPV 评估；
- 外部验证集的构建方式与排除标准。

DeepSeek
