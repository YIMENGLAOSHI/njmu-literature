# AI 驱动的双任务预测模型：同时分层 NSCLC 免疫治疗的疗效与毒性（*PLOS Digital Health*，2026）
证据基础：全文（*PLOS Digital Health*，2026;5(8):e0001568；DOI: 10.1371/journal.pdig.0001568）

## 第二遍：证据强度与结论边界

### "双任务"实际上是两个独立的单任务模型加一个合成指标

题目与摘要用"dual-task prediction model""co-stratifying"来描述，但 Methods 显示：对 irAE 与 ICI responder 分别训练分类器，分别调参、分别选模型，最后再用一个"Joint AUC (C-index)"把两个任务的排序合成一个数。真正意义上的多任务学习应共享表示、联合优化损失，并输出联合概率；本文没有给联合概率，也没有给两个结局的联合分布（例如" responder 且无 irAE"的四格风险）。因此"co-stratification"目前只是两个边际 AUC 的加权组合，无法回答临床最关心的问题：这位患者同时"有效且安全"的概率是多少？把两个边际指标拼成一个 0.866，并不能证明联合分层成立。

### 结局的时间属性被忽略，"无进展者伴 irAE"是一个受随访长度定义的组

irAE 从治疗开始一直监测到停药后 1 年；疗效按最佳总体反应评定。两个结局都依赖随访时长：治疗时间越长、生存越久，越有机会出现 irAE，也越有机会达到最佳反应。作者把"non-responder with irAE"与"responder without irAE"做 PNI 比较，却没有处理这种保证时间偏倚（guarantee-time bias）——前者可能是"进展前刚好出现 irAE"的人，后者是"活得够久、评估够充分"的人。基线 PNI 与这个分组相关，不能直接读作"营养状态决定疗效与毒性"。

### 外部验证只验证了"共享临床特征"，没有验证模型

Methods 写"a previously reported cohort from Jiangsu Provincial Hospital was used as an external validation set"，但讨论的局限性又写"model-level external validation of the complete CDML–DenseNet framework was not performed"。两句合起来的意思是：外部队列只用于验证 PNI 等临床特征的关联，完整影像模型没有外部验证。摘要与题目没有区分这一点，读者容易以为 0.85/0.866 已经过多中心验证。单中心、单台 LightSpeed VCT、单一重建参数，使影像组学与深度学习特征的泛化性完全未知。

### PNI 的"关键特征"地位来自 SHAP，而不是因果或增量

SHAP 显示 PNI 在两个任务中都重要；随后作者比较了四个亚组的 PNI 均值，发现"无反应但有 irAE"组最低（46.8±8.8，P<0.05）。这是一个未调整的组间比较，没有控制分期、PD-L1、治疗方案（64.6% 为联合化疗）、肝转移与体能状态；PNI 本身由白蛋白与淋巴细胞计算，二者都受肿瘤负荷、炎症与治疗影响。把 SHAP 的重要性排名与一个未调整的均值差异合起来，就得出"PNI 是识别无反应且有毒性的实用工具"，证据链跨了两步：重要性不等于预测增量，组间差异不等于可用的切点。

### "cost-effective PNI"与模型的实际成本不匹配

摘要在最后一句强调 PNI"readily available and cost-effective"，但本文的模型并不是 PNI 模型，而是"临床 + CT 影像组学 + DenseNet"的融合模型；要得到 0.85/0.866，需要分割、特征提取与 GPU 推理，成本远高于一次血常规。作者没有报告单独使用 PNI 的 AUC，也没有报告"去掉影像、只用临床"的降幅。把最便宜的一个组分单独拿出来做成本论证，会让读者误以为整个工具可以低成本落地。

### 无法核实（需补充材料）

四格联合风险的分布；"Joint AUC"的精确定义与权重；外部验证集的样本量、结局与用途；PNI 亚组比较是否调整协变量；单用 PNI 的 AUC；治疗方案分层结果；irAE 与疗效的随访时长分布——正文与可见补充材料未提供，本批判无法核实。

DeepSeek
