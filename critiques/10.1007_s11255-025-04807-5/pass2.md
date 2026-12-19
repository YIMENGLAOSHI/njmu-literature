# 可解释机器学习模型用于心脏手术后急性肾损伤的早期预测（*International Urology and Nephrology*，2026）
证据基础：全文（*International Urology and Nephrology*，2026;58:1499–1509；DOI: 10.1007/s11255-025-04807-5）

## 第二遍：证据强度与结论边界

### 外部队列的 AKI 发生率是 86.9%，而训练队列是 22.6%

摘要与结果都写外部队列 1174 人中 AKI 占 86.9%（1020 例），本地队列 22.6%（514/2277）。同一疾病、同一 KDIGO 标准，两组相差近四倍。作者给的解释只有一句"MIMIC-IV primarily includes Intensive care unit (ICU) patients, in whom the baseline risk of AKI is substantially higher"。但 CSA-AKI 的 86.9% 已接近"接受心脏手术的 ICU 患者人人发生 AKI"，这更像结局判定口径不同（是否纳入尿量标准、基线肌酐如何取、术后 7 天内查几次肌酐）而非人群风险不同。若两边的结局不是同一个构念，外部队列算出的 0.847 就不是对同一目标的验证。

### 两个最重要的预测因子在外部队列里并不存在

全文反复强调"intraoperative RBC transfusion and CPB time consistently ranked among the top five"。MIMIC-IV 是 ICU 的电子病历数据库，不含体外循环时长与术中输血记录——表 2 的变量清单里也确实没有 CPB time 一行，只有"Intraoperative red blood cell transfusion (U)"，其取值为 AKI 组 1.8（1.8, 2.0）、非 AKI 组 1.8（1.7, 1.8）。一个输血量变量的四分位距窄到 0.1–0.2 U、两组中位数完全相同，不像真实测量值。在缺少两个核心预测因子的情况下得到 0.847，只能说明模型在外部队列实际依赖的是剩余九项术前变量；这与"external validation confirmed model robustness"是两回事。

### 讨论的局限性一栏与摘要直接冲突

局限性段写"The study population was relatively homogeneous, and the model lacks external validation. Future research should focus on validating these findings in larger, multicenter cohorts"。而摘要、结果、讨论前段都在讲"External validation confirmed model robustness""The robustness and generalizability of the models were confirmed in this independent dataset"。同一篇文章同时声称已做外部验证与未做外部验证，读者无法判断作者自己相信哪一个。这类矛盾通常来自改稿时只更新了一部分段落，但它直接影响结论的可信度。

### 在 86.9% 的基线患病率下，"准确率 87.3%"等于什么都没做

若把所有人都判为 AKI，准确率就是 86.9%。正文引用的 RF 87.3%、ENS 83.7%、SVM 78.2% 与之相比，只有 0.4 个百分点的优势，甚至更低；表 4 中 LR 的 89.69% 正是"全判阳性"的产物（敏感度 100%、特异度 21.43%）。作者用"high accuracy across models"总结混淆矩阵，但在这个患病率下准确率不是一个有区分力的指标，应当报告的是敏感度、特异度、PPV、NPV 与校准。

### 没有与任何现有评分正面比较

引言批评 Cleveland Score、SRI、AKICS"have shown suboptimal predictive performance in Chinese cohorts"，却没有在同一批数据上重算这三个评分的 AUC。没有这一步，"我们的模型更好"只是一个未被检验的比较。同样，文章声称加入术中变量能提升预测（引 ref 14 的"reclassified approximately 40% of patients"），但本文没有构建"仅术前变量"的对照模型，因此无法回答术中变量究竟带来多少增量。

### SHAP 解释被当作机制证据

图 7 给出 11 个特征的 SHAP 排序与两个个体病例的力图。SHAP 描述的是模型内部的贡献分配，不是因果效应；输血量与 AKI 的强关联完全可能由"病情重→输血多→AKI 多"这一条共同原因链解释。文章用"may be due to oxidative stress and inflammatory response induced during RBC transfusion"把关联转成机制，又引用一项显示限制性输血与宽松输血 AKI 无差异（RR 0.99，0.90–1.09）的 meta 分析（ref 17）——这条证据恰恰不支持"输血致 AKI"，作者却把它作为支持性引用。

### 结论边界

可以保留：在南京第一医院 2016–2023 年的 2277 例择期 CABG/瓣膜手术中，用 11 项术前与术中变量构建的树模型在随机划分的内部验证集上达到 AUC 0.85 左右，且输血量与 CPB 时长在各模型中重要性靠前。必须降级：外部队列"验证了稳健性"的说法；ENS"最优"的判断（与 GBDT 相差 0.002，无检验）；任何关于"提高准确率即可改善预后"的推论；以及把 SHAP 排序读作因果机制。

### 无法核实（需补充材料）

- 外部队列的 AKI 判定口径（是否含尿量、基线定义、肌酐检测频次）；
- 外部队列中 CPB 时长与术中输血如何处理（缺失、插补还是剔除）；
- 表 2 中输血量 1.8（1.8, 2.0）的来源与单位；
- 外部验证的校准曲线与校准截距/斜率；
- 与 Cleveland/SRI/AKICS 的同期比较；
- 仅术前变量模型的 AUC；
- 各模型的决策阈值与净收益；
- 是否存在重复手术患者；
- 训练集指标是否在 SMOTE 数据上计算；
- 结论段"improve outcomes"所依据的干预数据。

DeepSeek
