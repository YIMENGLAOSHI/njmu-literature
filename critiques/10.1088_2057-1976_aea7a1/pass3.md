# SSCA-DIPNet：结构化稀疏与通道注意力深度图像先验网络用于高加速 MRI 重建｜Biomedical Physics & Engineering Express，2026

**非全文批判（仅摘要+元数据）**

## 一、摘要只给方向不给数字

摘要通篇没有一处定量结果：无 PSNR/SSIM 绝对值，无相对提升幅度，无重建时间，也无层数、迭代数、参数量。方法类论文的摘要应至少给一个代表性设置（如 10× 下某数据集的 PSNR/SSIM 与差值），"consistently outperforms"无法替代数值。

## 二、最高级与形容词堆叠

"outstanding""robust""refined""fresh paradigm"集中在结论段，支撑它们的量化信息为零。尤其"offering a fresh paradigm for iterative-unfolding MRI reconstruction"——本工作明确以 ISTA-Net+ 为基座，属在既有范式内叠加模块，称"新范式"越级，宜改为"在该范式内引入三项可插拔模块"。

## 三、方法描述的层级不对称

SSM 与通道注意力 DIP 各有一句功能描述（"differential feature preservation""artifact repair"），而"globally learnable fusion mechanism combined with symmetric loss"只有一个名词短语：融合的是何层级特征、对称损失对称在何处（k 空间/图像域？前向/反向？）均未说明，读者无法判断第三项是否真是独立贡献。

## 四、背景句过于笼统

"existing methods flawed"未指明缺陷类型（伪影、过度平滑、还是需大量训练数据），导致"data-efficient"这一卖点缺少对照物。结果段把数据集规模、加速倍数与指标挤进近 60 词的长句，建议拆为"数据—设置—指标"三句。

## 五、缺可复现性三要素

摘要未提代码与模型权重是否公开、训练数据来源与使用许可、超参搜索策略。医学影像重建已有较成熟的复现惯例（数据划分、评估脚本、掩码生成方式），本文一字未提。

## 摘要未交代（本遍所关注）

- 代码、权重与评估脚本是否公开：无法核实（需全文）
- 训练数据来源与使用许可：无法核实（需全文）
- 随机种子、超参搜索与训练轮数：无法核实（需全文）
- 三模块缩写与全称的对应关系：无法核实（需全文）

DeepSeek
