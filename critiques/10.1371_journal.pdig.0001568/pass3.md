# AI 驱动的双任务预测模型：同时分层 NSCLC 免疫治疗的疗效与毒性（*PLOS Digital Health*，2026）
证据基础：全文（*PLOS Digital Health*，2026;5(8):e0001568；DOI: 10.1371/journal.pdig.0001568）

## 第三遍：写作、报告规范与可复现性

### 前瞻性声明与回顾性伦理自相矛盾

Introduction 写"to establish a well-annotated prospective immunotherapy cohort"，Ethics 却写"Considering the retrospective nature of the study, informed consent was waived"。同一项研究不可能同时是前瞻性队列与回顾性豁免知情。若为回顾性病历+影像，应删去 prospective；若确为前瞻性招募，应说明知情同意方式与失访。这一矛盾直接影响对数据质量与偏倚的判断：前瞻性队列的 irAE  ascertainment 与回顾性病历回顾完全不同。

### 没有按 TRIPOD+AI 报告，校准与决策曲线缺席

本文属于多模态预测模型的开发与验证，却未声明 TRIPOD+AI，也没有清单。全文只报告 AUC 与 DeLong 检验，没有校准斜率、截距、校准图、Brier 分数或决策曲线分析。AUC 衡量排序，不衡量"预测概率是否准确"；在免疫治疗决策中，医生需要的是"这位患者发生 Grade ≥3 irAE 的绝对风险"，而不是一个排序。没有校准，0.85 的 AUC 无法转化为可用的风险阈值，也无法与已有模型比较。

### "Joint AUC"重复了单任务数值，定义与计算不可复算

Results 写 ICI responder 的 AUC 为 0.866（95% CI 0.819–0.908），Joint AUC 也是 0.866（同一 CI）。两个不同指标给出完全相同的点估计与区间，读者无法判断是排版错误、指标混用，还是 Joint AUC 被定义成了某个单任务的别名。Methods 对 Joint AUC 只有一句"we calculated the Joint AUC (C-index) for co-stratifying both irAE and treatment response"，没有给公式、权重、是否允许一个任务补偿另一个任务。缺少这一段，Table 3 的全部比较都无法复核。

### 样本、事件与划分的报告不足

333 例、Grade ≥3 irAE 38 例（11.4%）、测试集 67 例；文中没有给测试集的阳性事件数、混淆矩阵、敏感度/特异度/PPV/NPV，也没有给样本量或功效论证。Table 1 显示随机划分后鳞癌比例（34.2% vs 19.4%，P=0.029）与肝转移（9.0% vs 20.9%，P=0.012）在训练/测试集间不均衡，说明 8:2 随机划分没有按这些预后因素分层；作者只写"no differences were detected in other clinical characteristics"，没有讨论这两处不均衡对测试性能的影响。

### 数据、代码与模型权重

数据可得性写得很规范：NGDC PRJCA062815，因伦理与在研项目限制暂不公开，符合隐私要求；代码放在 GitHub（CT_Classfication），这是加分项。不足是：没有模型权重、没有特征清单与标准化参数、没有影像分割掩膜、没有说明代码对应的 commit/版本；数据"未来公开"意味着当前不可复现。对一篇以 AI 模型为核心的论文，至少应提供推理脚本与训练配置，使第三方能在自有数据上复跑。

### 多模态、单中心与外部验证的表述

全文的影像数据来自单一医院、单台 LightSpeed VCT、单一重建参数；外部验证只验证了临床特征，没有验证完整模型（讨论中已承认）。但摘要与题目没有体现这一限制，读者会以为模型已在外部人群验证。更合适的表述是"单中心开发、外部临床特征关联验证"，并在摘要中明确"完整模型尚缺外部验证"。此外，irAE 归因虽由两名医师+第三名资深医师复核，值得肯定，但未说明是否对治疗反应与 irAE 的判读相互盲法。

### 无法核实（需补充材料）

TRIPOD+AI 清单；校准与 DCA；Joint AUC 公式与权重；测试集混淆矩阵；单用 PNI 的 AUC；缺失数据（PD-L1、驱动基因）的处理；外部验证集的样本量与结局；模型权重与推理代码版本；分割 ICC；是否与既往发表队列重叠——正文与可见补充材料未完整提供，本批判无法核实。

DeepSeek
