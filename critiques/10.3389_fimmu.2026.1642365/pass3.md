# 新辅助化疗联合免疫治疗后 McKeown 食管切除术前 AISI 与 CALLY 对术后肺部并发症的关联及增量预测价值 · Frontiers in Immunology · 2026
证据基础：全文

## 一、结构上的模板与修订残留

引言第 1 段以"In this study"起句陈述背景，中段以"In the present study"定义终点，后段又以"In our study design"说明选因，同一句式承担三种不同功能，读来像同一模板填空。讨论中同一句判断出现两次——"if the predictive utility were overstated, the conclusion could be biased"——分别见于局限性段（以"Several limitations should be acknowledged"起头）与其后紧邻的一段，前后文几乎逐句复述，属修订过程合并失败。局限性段被排在临床意义段之后、总结段之前，同时又以序号"First…Finally"另起一套逻辑，与 PDF 分栏错位叠加，须在排版层面重排。

## 二、TRIPOD 关键条目缺项

缺：样本量依据；缺失数据的数量与处理方式；完整模型公式（3.4 段只给不含协变量的两指标模型 logit=-0.501+0.183×(AISI/100)-0.077×CALLY）；校准斜率与截距；乐观校正方法；NRI/IDI；预设亚组与敏感性分析清单。方法 2.5.10 仅写 R 4.2.2 与 Python 3.12，未列包名与版本（rms、pROC、MatchIt 一类），第三方无法重跑。

## 三、数字内部一致性的逐项核对

3.4 段公式与表 3 自洽：exp(0.183)=1.201、exp(-0.077)=0.926，与模型 4 的 1.195/0.926 基本吻合；表 4 与 3.5 段的 AUC、敏感度、特异度逐一对应；摘要所报 aOR 与表 3 模型 4 完全一致。唯一需要解释的数值巧合是：表 4 中 AISI 单指标一行的 PPV 0.529 与敏感度相同、NPV 0.710 与特异度相同。按发生率 38.1%、特异度 0.710 反算 PPV=0.529×0.381/(0.529×0.381+0.290×0.619)=0.529，实为可解释的重合，不宜误判为排版错误；但作者应在表注中说明，否则读者极易误读。真正需重算的是表 2 的区间（见第一遍）。

## 四、伦理与审批的口径冲突

方法 2.1 段写"经南京医科大学机构伦理委员会批准（KY-2024-374-01）并豁免知情同意"，Ethics statement 又写"reviewed and granted exemption"，"批准"与"豁免审查"两种法律状态混用；研究在淮安市第一人民医院完成，批件出具方为南京医科大学，二者关系未说明；批件号为 2024 年，数据自 2019 年起采集，追溯审批的时点亦未交代。

## 五、数据与代码可得性不足

Data availability 只写"结果包含于正文与补充材料，可向通讯作者索取"，未提供去标识数据集、分析脚本或补充材料清单。正文引用了 Supplementary Figure 1–3 与 Supplementary Table 1–2（分布图、协变量平衡图、匹配队列 ROC、匹配前后基线表、匹配队列回归表），但这些关键材料不在所提供文本内，无法核实其内容与完整性。图 2 仅呈 ROC 曲线，图注未列各模型 AUC 的 95%CI 与 DeLong P，数值只出现在表 4，图文信息不对等。

## 六、参考文献与论点错配（可核实项）

讨论"Several points deserve emphasis"一段以 ref 24（Kubo，GNRI 与食管切除结局）支撑"PPC 负担超过三分之一"；"Such a pattern is clinically plausible"一段以 ref 39（Natarajan，机器学习模型持续评价框架）支撑"不同生物标志物捕捉不同易感性成分"；"This attenuation should not be viewed as contradictory"一段以 ref 40（Arifin，部分验证偏倚校正）支撑"匹配后判别力下降的常规解释"。三处引用与论点不对应，属应替换的引用错误；参考文献 42、43 在正文出现但未被具体论点锚定。

## 七、时间线与写作声明

首页 RECEIVED 2025-06-06，而队列截至 2025-12，这一矛盾在正文、图 1 与伦理段均无说明。作者声明未使用生成式 AI（Generative AI statement），但上述模板句、重复段与表述漂移提示写作过程需作者自行确认。建议按 TRIPOD 2015 清单逐条补齐，并随文发表可复现代码与去标识数据字典。

DeepSeek
