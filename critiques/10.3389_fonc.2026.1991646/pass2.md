# PSMA PET 与多参数 MRI 影像组学预测前列腺癌 Gleason 评分：一项多中心研究（Development and validation of PSMA PET and multiparametric MRI radiomics to predict Gleason score in prostate cancer: a multicenter study）

*Frontiers in Oncology*，2026 年（16:1991646）

证据基础：全文

## "PET 带来增量"这一主张没有站住

外部验证中，ADC 单模态 AUC 为 0.881，T2WI+ADC 为 0.855，PET+T2WI+ADC 为 0.894（表 3）。融合模型相对 ADC 单模态只高 0.013，两者的 95%CI（0.781–1.000 与 0.741–1.000）几乎完全重叠；融合模型相对 T2WI+ADC 的 +0.039 也未做差异检验。四个模型的特异度集中在 0.926–0.963、敏感度均为 0.714，说明它们的差别主要表现在阈值而非排序能力上。内部测试集同样如此：ADC 0.897 与融合 0.915 仅差 0.018。因此这篇以"PSMA PET 与 mpMRI 联合"为卖点的论文，数据实际给出的是"未观察到 PET 的明确增量"，而讨论第 3 段仍写"Adding PET to T2WI and ADC raised the external AUC from 0.855 to 0.894"，把 0.013–0.039 的差异当作互补性的证据。

## 单模态性能的跨中心崩塌提示不稳定

PET 单模态从内部 0.888 掉到外部 0.709，是全表最大的跌幅。作者归因于示踪剂差异与 PET/CT 与 PET/MR 的设备差异，这一解释方向合理，但未做分层验证（补充表 S1 已列示踪剂分布，正文未据此分层），也无法排除单纯的小样本波动。当单模态如此不稳定、融合模型却稳定时，更可能的解释是融合模型的性能由 MRI 主导，PET 权重有限。

## 外部验证的异质性混合了三重来源

三个中心在设备（两台 Biograph mCT 加 3.0 T Verio 与一台 UPMR790 PET/MRI）、序列参数（层厚 4 mm 与 2.5／3 mm、TE 与 FOV 均不同，表 1）与示踪剂（[18F]F-PSMA-1007、[68Ga]Ga-PSMA-11、[18F]AlF-PSMA-BCH）上均不一致。作者未做 ComBat 或其他批次校正（局限中已承认），因此"外部验证成功"这一结果无法归因于任何单一因素，也无法判断失败时该调整哪一环。对影像组学而言，缺少扫描仪与重建参数的稳定性分析，"可迁移"就只是一个观测而非结论。

## 目标变量与临床问题的错位

研究把 GS≥8 定义为高级别，做二分类。但临床上真正需要无创判断的是"是否存在 ISUP 4–5 成分"，而穿刺最高 GS 只反映取材到的最高级别区域。以影像组学预测"最高针 GS"，等于用整体影像特征推测局部最高分级，目标本身包含空间采样噪声。作者在讨论中承认"does not provide finer grade-group prediction"，但对采样噪声的影响未作讨论。

## 缺少与常规路径的比较

全文未报告 PSA、PSA 密度、前列腺体积、PI-RADS 评分等常规变量的预测性能，也未与放射科医师读片比较，更没有增量分析（如 radiomics 加入 PI-RADS 后的 NRI／IDI）。因此无法回答"这套流程是否优于现有路径"。结论段写"provides a non-invasive and quantitative approach for predicting intraprostatic lesions"，措辞尚属克制，但摘要的"promising performance"与讨论的"clinical robustness and transferability"已超出可比证据。

## 可支持的结论边界

数据能支持的是：在一个以 A 中心开发、B 与 C 中心共 41 例验证的设计中，基于 T2WI、ADC 与 PSMA PET 的影像组学模型对 GS≥8 达到约 0.89 的外部 AUC，其中 MRI 序列贡献了主要判别力；在 41 例、14 个事件的规模下，各模型之间无法排序。不能支持的是"PET 与 MRI 具有互补价值""可替代或减少活检""具备跨设备跨示踪剂的稳健性"。作者在局限中已写出"should not be read as generalizability across all vendors, protocols, or tracers"，这句话应当同时出现在摘要中。

## 一项被低估的设计缺陷的后果

若将讨论第 3 条所述"PET 在穿刺后一周内完成"与排除标准"影像与病理间隔不超过 2 周"合并考虑，则本研究的多数病例中参考标准先于指数试验。这不会改变 AUC 的计算方式，却改变了它的含义：模型可能部分学到了穿刺后改变（出血、炎症、针道）而非肿瘤分级本身。这一缺陷无法通过事后统计修补，只能通过重新采集"影像先于穿刺"的病例来回答。

DeepSeek
