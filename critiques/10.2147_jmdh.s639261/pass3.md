# 急诊平扫 CT 风险影像评分预测脑肿瘤神经病理分级：一项经病理验证的研究（Emergency Non-Contrast CT-Based Risk Imaging Score for Predicting the Neuropathological Grade of Brain Tumours: A Pathology-Validated Study）

*Journal of Multidisciplinary Healthcare*，2026 年（19:639261）

证据基础：全文

## 声称遵循 STARD，但关键条目缺失

方法首段写明"Reporting followed the relevant items of the STARD 2015 statement"（引文第 29 条）。按该清单核对，本文至少缺以下几项：受试者流程图与逐级排除人数（只给"最终纳入 126 例"）；筛查总数与不符合纳入标准者的人数；不可判读或图像质量不合格者的例数与处理；指数试验与参考标准之间的时间间隔；三个血清标志物是否存在未测、复孔失败或超出标准曲线范围的样本。文中对 ELISA 只写"批内与批间 CV 控制在可接受范围（<10%）"，未给实测值。

## 方法段整段重复

"Statistical Analysis"一节中，"Internal validation of the eight-sign ERIS-based model was performed using 1,000 bootstrap resamples with optimism correction…the mean optimism across the 1,000 resamples was then subtracted from the apparent AUC"整段逐字出现两次（同页相邻）。这类重复通常意味着修订时粘贴失误且未通读校样；它与前述 AUC 0.92／0.96 的矛盾并置，会让读者怀疑数字是否也经历了同样的复制粘贴。

## 拼写、缩写与体例

表 1 与表 3 均把"subfalcine herniation"写作"Subfaicine herniation"，此错在两处重复出现；"ICC [3.1]"在方法中出现，但正文未解释选用何种 ICC 模型；正文与图表对"high-risk group"与"high-grade group"混用，而前者在 3.2 节之后专指 ERIS 分层、后者指病理分级，两个概念字面相近却含义不同，易致误读。英文时态与人称在方法与讨论间不统一（讨论使用"we constructed""we provide"的强断言式）。

## 数字的报告粒度不一致

AUC、OR 及准确度类指标均给 95%CI，唯独 PPV 88% 与 NPV 83% 只有点估计（摘要与结果皆如此），而这两个数恰恰最依赖患病率、最需要区间来提示不确定性。风险分层比例 5.9%、56.6%、94.9% 在图 6 中标了 95%CI，正文却只给点值。同一篇论文内同类指标的报告标准不统一，属体例问题，但会放大读者对 PPV 的误用。

## 图件性质说明值得肯定

图 1 图注明确写"Schematic illustrations, not real patient images or histology"，避免了把示意图误当病例影像，这一声明在同类论文中并不常见，应予肯定。相比之下，图 2、图 3 的箱线图与散点图未标注各组例数，图 4B 的列线图未给刻度换算说明与使用示例，读者无法照图完成一次实际计算。

## 数据与代码：完全缺失

全文无数据可得性声明、无补充材料、无分析代码。方法与结果给出了 R 4.2.1 与 pROC 包，但无脚本、无随机种子。126 例、8 个二／三级征象的单中心数据完全可以去标识化后共享，缺失声明使任何外部复核都只能停留在文字层面。此外，伦理批号写作"[20,240,374]"，括号内带逗号的格式异常，需核对原始批件；全文亦无研究注册号。

## 讨论与局限的写作水准

局限部分列了六条（两中心、谱偏倚、出血掩盖征象、标志物采样与稀释、等权评分、缺外部验证），逐条对应真实缺陷，且讨论在解释机制时反复使用"biologically compatible rather than mechanistically confirmatory""should not be interpreted as direct mechanistic validation"（讨论第 2 段），措辞克制。这说明作者对研究边界的判断是清醒的，问题主要集中在数字校核与报告完整度，而非概念失守。也正因如此，AUC 的三值矛盾更显突兀——它更像是编辑流程的失败，而非作者认知的失败。

## 语言风格与信息密度

正文大量使用修辞性长句，例如"a window measured in hours, occasionally in minutes"，以及讨论中成串的比喻（"front line""bridge the critical window"）。这类文字提升了可读性，却稀释了方法细节的密度：全文没有一句说明 CT 与手术相隔多少天、没有一句说明两名放射科医师各自独立判读与最终共识值的差异分布。对一篇诊断准确性论文，后者比前者重要得多。

DeepSeek
