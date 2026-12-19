# 基于 CT 肺动脉造影的可解释肺血栓栓塞深度学习识别模型（*Frontiers in Cardiovascular Medicine*，2026）
证据基础：全文（*Frontiers in Cardiovascular Medicine*，2026;13:1864916；DOI: 10.3389/fcvm.2026.1864916）

## 第三遍：写作、报告规范与可复现性

### 中心数量前后矛盾

方法 2.1 写"the three participating centers"并称伦理批件来自这三家；同一段又说内部数据来自常州市第二人民医院与江苏省人民医院，外部验证来自"the other three hospitals"。二加三等于五，与"three participating centers"直接冲突。摘要只写"multiple centers"，回避了具体数目。多中心研究的中心构成是最基本的报告项，此处无法自洽，读者无法判断外部验证究竟覆盖几家、是否存在中心间数据重叠。

### "连续入组"与倾向性评分匹配不能并存

结果称"the final analytic sample comprised 1,466 consecutive patient studies"，但方法明确做了 1:1 倾向性评分匹配，从连续筛查人群中筛出 684 对。经过匹配的样本不再是"连续"样本，其阳性率被人为设定为 50%，与真实急诊人群的 PTE 患病率无关。这一表述不只是措辞问题：它会让读者误以为报告的敏感度/特异度可直接用于临床人群，而实际上所有性能指标都建立在 1:1 的人工患病率之上。

### 关键表格数字与常识冲突却未加说明

Table 3 的"Total slices"（1,368 例共 8,946 层）与"Total annotated emboli"（5,732 个）并列，读者自然会产生"每例仅 6.5 层、每层近 0.64 个栓子框"的疑问。若按 PTE 患者计，684 例贡献约 8,946 层，则几乎每一层都含栓子——这意味着阴性层主要来自对照组，患者级"平均概率"会被人为拉开。作者既未解释层数如何得出，也未在讨论中评估这一数据构造对 AUC 的影响。对于一篇以数据管线为核心的方法学论文，这是必须交代的内容。

### 缺少 AI 诊断研究报告规范

未提供 CLAIM（Checklist for Artificial Intelligence in Medical Imaging）或 STARD-AI 清单；未报告训练/验证/测试划分是否按患者进行；未报告类别不平衡、切片抽样比例、每例假阳性数、模型参数量与推理时延（仅称"near real-time velocity"，无毫秒数）；未报告三名标注者的组间一致性。上述均为 AI 影像研究报告的最低要求。

### 数据与代码不可获得，复现性为零

数据声明为"available from the corresponding author upon reasonable request"，模型权重、训练脚本、切片清单均未公开；超参数表只列 8 项，其余"followed the default settings"。在方法细节（切片选择、聚合方式、阈值确定）本身就不完整的情况下，外部团队无法复现 AUC 0.777 这一核心结果。

### 语言与论证风格

"remarkably robust""genuinely acquired""invaluable safeguard""pierce the black-box""seamless clinical integration"——这些表述在结果部分反复出现，带有明显的推广语气。特别是"confirms that the network has genuinely acquired the morphological features"一句，把一个 AUC 数值当作机制证明，属于论证跳跃。学术写作应把"模型表现如何"与"模型学到了什么"分开陈述，后者需要消融、遮挡实验或跨域测试，而非两个相近的 AUC。

### 无法核实（需补充材料）

参与中心的确切数量与伦理批件对应关系；连续入组到匹配的筛选流程数字；切片选取规则与阴性层来源；训练/测试是否按患者划分；推理时延与参数量；标注者一致性；模型权重与代码；CLAIM 清单——本批判依据可见 PDF 无法核实。

DeepSeek
