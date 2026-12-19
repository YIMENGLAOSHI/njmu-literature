# 可解释机器学习模型用于心脏手术后急性肾损伤的早期预测（*International Urology and Nephrology*，2026）
证据基础：全文（*International Urology and Nephrology*，2026;58:1499–1509；DOI: 10.1007/s11255-025-04807-5）

## 第三遍：写作、报告规范与可复现性

### 按 TRIPOD+AI 逐项点名，缺的是能让人复现的那一半

预测模型报告规范里，本文做到了：数据来源、结局定义（KDIGO）、候选变量、缺失处理（missForest）、特征选择（Lasso）、区分度与校准图、决策曲线、SHAP。缺的是另一类条目：模型方程或序列化文件、超参数与调参范围、随机种子、每个模型的完整预测公式、校准截距与斜率、决策阈值及其对应的敏感度/特异度、亚组（性别、年龄、CKD 分期）性能、外部验证时的缺失数据处理。对树模型，没有超参数就无法复现；对一款声称可"在手术结束时"使用的工具，没有阈值就没有临床用法。全文未附 TRIPOD+AI 清单。

### 数据可得性声明与文章内容相反

"Data availability: No datasets were generated or analysed during the current study"——本文分析了 2277 例本地病历与 1174 例 MIMIC-IV 记录，这句话与事实直接冲突，属于模板残留。它同时意味着作者没有承诺提供任何建模脚本、变量字典或预测公式。MIMIC-IV 本身可通过 PhysioNet 申请获取，但本地队列的变量定义（例如"Cardiac arrest"如何编码）无从复核。

### 表格里的数字需要先对齐才能读

表 3 与表 4 的列依次是 AUC、Accuracy、Sensitivity、Specificity、PPV、NPV、F1，数值在版面上交错排列，读者很难判断某个数字属于哪一列。具体的不一致有四处：表 4 的 SVM AUC 置信区间上限 91.92 与表 3 训练集 SVM 相同，疑为复制；正文混淆矩阵的六个数（87.3、83.7、83.7、81.2、80.4、78.2）与两张表都对不上；表 1 的"Cardiac arrest"在 AKI 组为 347（96.4%）、非 AKI 组 1116（90.5%），与临床定义段的"unexpected perioperative cardiac arrest event, rather than the arrested heart status during CPB"自相矛盾——若真是意外心脏停搏，不可能九成以上患者都发生；表 1 同时列出 CKD 4 期 2 例、5 期 2 例，而排除标准写明"preoperative eGFR < 30 ml/min per 1.73 m²"。

### 图注只写到"是什么"，没写到"怎么算"

Fig. 2 的图注是"Screening important features by Lasso regression … 10-fold cross validation method to determine the number of important features (The second line corresponds to the number 11)"，没有说明 λ 的选取规则（lambda.min 还是 lambda.1se）、样本量、以及是否在训练集内完成。Fig. 3 的图注列出六个子图对应的模型，但没有说明重要性指标是基尼不纯度、增益还是置换重要性。Fig. 4 的图注写"a–c ROC curves (a), calibration curves (b), and DCA curves (c)"，而正文引用的是 Fig. 4a、4b、4c 三个子图，编号与图注的子图字母对不上（外部验证图注则写 d–f）。

### 参考文献与论断的匹配度

讨论写"we confirmed several well-established high-risk factors for CSA-AKI, including hypertension, diabetes, CKD, BMI, and reduced ejection fraction (EF)"，但表 1 显示糖尿病在训练集两组间为 18.1% 对 11.8%（P = 0.002）、在内部验证集为 15.6% 对 9.6%（P = 0.037），BMI 与 EF 的差异则分别来自中位数与均值比较，"confirmed"一词超出了描述性表格能支撑的范围。ref 17（限制性 vs 宽松输血，RR 0.99）被用来支撑"输血增加 AKI 风险"，方向相反。

### 术语与拼写

摘要与正文多处拼写错误："Additionly"（应为 Additionally）、"SHPA diagram"（应为 SHAP）、"ulinastatin adminstration"（administration）、"XGBT"与"XGBoost"混用、"ENS"在方法段与结果段指代不同组合。方法段把 eGFR 的排除阈值写成"preoperative eGFR < 30 ml/min per 1.73 m²"时中间断行，读者容易误读为"per 1.73 m"。这些不影响结论，但在一个以"可解释"为卖点的模型报告里，术语的一致性是可解释性的前提。

### 数据、材料与伦理披露

伦理为南京市第一医院 KY20190404-03-KS-01，回顾性研究免除知情同意，符合惯例；MIMIC-IV 的使用未说明是否完成 PhysioNet 的培训与数据使用协议。资助为国家自然科学基金 82170698 与南京市卫生科技项目 YKK222206、YKK19169，无企业资助，利益冲突为无。作者贡献段对机器学习部分只写"MM contributed to machine learning analyses"，未说明谁负责代码。

### 无法核实（需补充材料）

- 模型方程、超参数、随机种子与代码；
- 校准截距与斜率；
- 决策阈值与对应的敏感度/特异度；
- 亚组性能；
- 外部验证中的缺失处理；
- "Cardiac arrest"的真实定义与编码；
- CKD 4–5 期病例与排除标准的冲突；
- Lasso 的 λ 选取规则；
- 图 4 子图编号；
- MIMIC-IV 数据使用协议；
- 训练集指标是否基于 SMOTE 数据；
- TRIPOD+AI 清单。

DeepSeek
