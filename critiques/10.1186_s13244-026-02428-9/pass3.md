# 基于 MRI 的深度学习影像组学列线图鉴别 FIGO 2023 I 期与 II–IV 期子宫内膜癌：多中心研究（*Insights into Imaging*，2026）
证据基础：全文（*Insights into Imaging*，2026;17:284；DOI: 10.1186/s13244-026-02428-9）

## 第三遍：写作、报告规范与可复现性

### 诊断准确性研究没有按 STARD 报告

这是一项以病理分期为参考标准的诊断准确性研究，但全文未声明遵循 STARD 2015，也没有提供清单。STARD 要求的条目——各期别参考标准的判定者与盲法、无法判定病例的处理、阈值预设、敏感度/特异度的置信区间、流程图各阶段人数——本文或缺或只有部分（Fig. 1 给了排除人数，这是加分项）。作者也没有声明 TRIPOD；本文既开发又验证模型，属于 TRIPOD 的 2b/3 类，应报告模型完整方程、校准斜率与截距、以及最终模型的可用形式。目前读者只能看到列线图的图形，无法复算任何一位患者的概率。

### 多中心伦理只列了一个中心的批号

伦理声明写"Institutional Review Board approval was obtained from the Affiliated Suzhou Hospital…（K-2025-322-K01）"，但研究纳入的是三家医院 2013–2023 年的患者，另外两家（淮安、以及中心 3）的伦理批准或豁免、数据使用协议均未提及。多中心回顾性研究通常需要各中心 IRB 批准或由牵头中心统一审批并附协作协议；只列一个批号，无法证明另外两家中心的数据使用合规。这一点在方法部分只有一行，却是研究合法性的基础。

### 读者实验被放进补充材料，等于没有报告

正文只有"DLRN assistance improved radiologists' diagnostic performance in the external test set, as shown in Supplementary Fig. S1"。读者人数、年资、是否放射科专科医师、读片顺序、是否交叉、洗脱期、是否提供临床信息、参考标准是否对读者盲、改善的 AUC 差值与置信区间，全部缺失。摘要却把"radiologists showed improved diagnostic performance"作为三项主要结果之一。对影像 AI 论文，读者研究是证明临床价值的关键环节；把它压缩成一张补充图，既无法评估，也无法复现。

### 模型与数据的可复现性

数据可得性写"not publicly available… available from the corresponding author on reasonable request"，没有代码、没有训练好的模型权重、没有特征名与系数。影像组学部分只给了 PyRadiomics 3.1.0、SimpleITK 2.4.0 与 3D ResNet-18，未说明是否遵循 IBSI 命名、重采样体素大小、灰度离散化 bin 宽、滤波参数（这些在补充材料 S3，但正文未摘要）。深度学习部分给了 PyTorch 2.9.1、AdamW、正类权重与早停，但未给学习率、batch size、训练轮数、早停监控指标与随机种子。第三方即使拿到原始影像，也无法重建同一模型。

### 统计报告的细节缺口

Table 2 给出准确率、敏感度、特异度，但只对应一个未说明来源的阈值（Youden？固定 0.5？），也没有给敏感度/特异度的 95% CI。五个模型在两个测试集上做了多组 DeLong 比较，未做多重性校正；DLRN 与联合影像组学的内部比较 P=0.050，恰好落在边界，作者却写成"higher"。校准只给 Brier 与曲线，没有校准斜率/截距；DCA 只有图形，没有各阈值下的净获益数值。对一篇以"决策支持"为卖点的论文，这些数值比 AUC 更接近临床决策。

### 结构、时程与术语

研究跨 2013–2023 年，而 FIGO 2023 分期是 2023 年才发布；作者是用新标准对旧病例重新分期，这会产生分期迁移（例如原先按 2009 标准归为 IB 的病例，按 2023 标准可能归为 IC 或 II），却没有讨论重分期的一致性、由谁完成、是否盲法。Methods 中"MRI, surgery, and relevant clinical/laboratory assessments were completed within 15 days"只说明时间窗，没有说明 MRI 与手术的先后顺序（虽为术前，但需明确）。术语上，"stage I"与"low-risk"、"stage II–IV"与"high-risk"被交替使用，而二者在临床上并不等价，这种替换会误导读者。

### 无法核实（需补充材料）

STARD/TRIPOD 清单；另外两家中心的伦理批准或豁免；读者实验的完整设计；各期别混淆矩阵；阈值选择规则；敏感度/特异度的 95% CI；校准斜率与截距；DCA 数值；影像组学参数与特征清单；深度学习训练超参数与随机种子；模型权重与代码——正文与可见补充材料未完整提供，本批判无法核实。

DeepSeek
