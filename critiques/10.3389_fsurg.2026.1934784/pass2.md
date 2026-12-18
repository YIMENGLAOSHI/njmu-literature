# 低位直肠癌术后吻合口漏的早期预测：临床因素与生物标志物结合的多中心机器学习模型开发与外部验证（Multicenter development and external validation of machine learning models for early postoperative prediction of anastomotic leakage after low rectal cancer surgery）

*Frontiers in Surgery*，2026 年（13:1934784）

证据基础：全文

## "预测"与"同期发现"的边界

模型输入包含术后第 3 天的 PCT、NLR 与 CRP 类指标，结局是 POD3 之后 30 天内首次记录的吻合口漏（方法"Definitions"节第 4 段设定了 landmark）。问题在于：若漏在 POD3 之前已亚临床发生，POD3 的炎症指标已被漏本身推高，模型实际做的是同期识别而非提前预测。作者用 landmark 设计部分回应了这一点，但全文未报告"从 POD3 采血到确诊"的中位间隔，读者无法判断领先时间是数小时还是一天。摘要中"early postoperative detection"与"prediction"混用，暴露了这一含混。

## 结局判定的异质性

AL 定义包含 Grade A 无症状影像学渗漏与"吻合器旁盆腔脓肿"，并以亚甲蓝经引流管试验作为辅助（方法"Definitions"节第 3 段）。但盆腔引流由术者术中决定、各中心与各年份不统一，作者亦承认"differential outcome ascertainment related to pelvic drain use cannot be excluded"（局限）。这意味着有引流管者更易被查出 Grade A 漏，而"盆腔引流"同时还是候选预测因子并进入多因素模型（表 2），结局判定与预测因子共享同一决策过程。事件定义越宽，模型越容易学到"谁被检查得更仔细"。

## 外部验证的独立性：真实但未检验迁移性

外部三院位于鲁南，内部三院位于长三角，地理分离与事件率差异（11.36% vs 7.95%）都是真实的异质性，这一点设计上做得比多数单中心研究好。但作者把"外部 AUC 0.935 且校准曲线接近对角线"直接读作 transportability，未报告校准截距、未做再校准前后的对比，也未按中心分层给出性能。外部集只有 63 例事件，分到三个中心后每院约 20 例，任何"跨院稳定"的结论都缺乏分辨率。

## 增量价值的核心主张未被检验

论文的卖点是"生物标志物带来增量"，但全文没有报告仅含临床与手术变量（BMI、手术方式、手术时间、出血量）的模型在同一外部集的表现，也没有纯逻辑回归模型的外部性能；讨论第 4 段却断言机器学习优于传统模型。缺少同数据、同验证集的对照，"PCT/NLR/白蛋白进入前五"只能说明它们在当前模型中贡献较大，不能说明加入它们改善了决策。

## 过拟合与性能的可信区间

训练集 70 例事件、9 个变量、五种算法、网格搜索（SVM 24 组、XGB 54 组、RF 108 组），有效搜索次数远超事件数。内测试 AUC 0.946、10 折交叉验证测试 AUC 0.9356、外部 0.935 三者几乎重合，而模型又是按交叉验证 AUC 挑选出来的；这种"过于整齐"的一致性更可能反映选择过程，而非稳健性。讨论自陈"overfitting cannot be fully excluded"，但结论段仍写"robust external validation"。

## 亚组与稳健性缺口

全文无按 Grade B/C 的敏感性分析（Grade A 的临床意义本就存疑），无按中心的分层性能，无按年份的分段分析。研究跨 2010–2022 共十二年，PCT 检测平台、吻合技术与围手术期管理必然变化，作者未讨论时间趋势。对一项以"跨中心泛化"为卖点的研究，这些是应补齐的基本稳健性检验。

## 结论边界

摘要与结论的措辞在本批论文中属较克制者："may support early postoperative identification""prospective confirmation and clinical-impact studies are required"，并明确模型不用于术前决策、不替代临床判断。可支持的结论是：在六家医院 2010–2022 年的回顾队列中，含 POD3 炎症指标的一组变量对"随后确诊的 AL"具有较强区分度；不可支持的是"改善结局""可用于分流"——后者需要影响性研究，作者已声明，这一点值得肯定。

DeepSeek
