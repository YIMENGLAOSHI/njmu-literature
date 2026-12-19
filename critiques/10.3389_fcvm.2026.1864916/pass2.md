# 基于 CT 肺动脉造影的可解释肺血栓栓塞深度学习识别模型（*Frontiers in Cardiovascular Medicine*，2026）
证据基础：全文（*Frontiers in Cardiovascular Medicine*，2026;13:1864916；DOI: 10.3389/fcvm.2026.1864916）

## 第二遍：证据强度与结论边界

### "高敏感筛查工具"的内部数据并不支持这一称号

摘要与结论反复使用"highly sensitive"：内部测试敏感度 74.53%、特异度 64.26%，外部队列 86.75%/54.46%。内部敏感度四分之三意味着每四例 PTE 就有一例未被提示，这在急诊筛查场景中不能称为高敏感；外部的 86.75% 是在特异度降到 54.46%、且阈值针对该队列单独调优后得到的。作者用外部的数字为整个模型定性，却回避了内部数据与操作点不一致的问题。

### 特异度 54% 的后果未被量化

在 1:1 匹配的队列中，54.46% 的特异度意味着接近一半的阴性患者会被标记。真实急诊 CTPA 的 PTE 检出率通常远低于 50%，此时阳性预测值会进一步下降：按敏感度 86.75%、特异度 54.46%、患病率 15% 估算，PPV 约 25%，即每四个警报只有一个是真阳性。文章没有报告 PPV/NPV，没有报告每例患者的假阳性框数，也没有估算放射科医师需要额外复核的工作量，却直接断言可"reduce missed diagnoses and accelerate triage"。在未做读者研究的情况下，"加速分诊"只是推测。

### AUC 的"内外一致"被当作泛化性的证明，逻辑不成立

作者写"the parity of the AUC metrics (0.777 vs. 0.778) highlights the structural resilience… confirms that the network has genuinely acquired the morphological features"。两个数字接近只能说明在该外部样本上的排序能力相近，不能证明模型学到了形态学特征而非中心特异性的扫描协议、重建参数或标注习惯。外部样本仅 98 例、来自少数中心、且同样经过 PSM 与切片筛选，其"独立性"有限；真正能支持泛化的是跨厂商、跨层厚、跨人群的前瞻性验证，本文没有。

### Grad-CAM 被当作"可解释性证据"，但没有任何量化

热图只做了视觉展示，没有与标注框计算重叠度，没有让盲法放射科医师评分"热图是否覆盖栓子"，没有报告热图在假阳性病例上的分布。Grad-CAM 的已知问题是高亮区域与模型实际决策依据未必一致，且对同一预测可有多种合理解释。用"we verified its strict adherence to relevant pulmonary vascular anatomy"来描述一次肉眼检查，是把定性印象写成验证结论。

### 结论从"辅助提示"滑向"临床部署"

讨论称该框架"facilitates seamless clinical integration""ideal candidate for background deployment within PACS to trigger automated pre-read critical alerts"，但研究没有做任何前瞻性部署、没有测量阅读时间、没有评估对漏诊率的影响、没有报告与放射科医师的对照。以回顾性、切片筛选、阈值后调的数据，直接跳到 PACS 常规部署的建议，跨越了临床验证的全部环节。

### 无法核实（需补充材料）

真实患病率下的 PPV/NPV；每例假阳性框数；放射科医师在有无 AI 提示下的阅读时间与准确率；Grad-CAM 与标注框的重叠度；外部中心的数量、设备与协议差异；切片筛选对患者级性能的影响——正文未提供，本批判无法核实。

DeepSeek
