# 单细胞转录组揭示糖尿病心肌病心脏淋巴管内皮细胞 PDK4 上调与 VEGF-C/VEGFR3 信号受损（Molecular Medicine，2026）
**非全文批判（仅摘要+元数据）**

## 一、实验单位与统计单位：摘要未给一只小鼠

摘要只说对 DCM 小鼠与对照心脏做了 scRNA-seq，未给每组只数、是否合并建库、每样本细胞数与测序深度。若每组仅 1–2 只，则所有"差异表达"都是细胞层面的伪重复——数千个细胞来自同一个体，不能当作独立观察。这是单细胞研究最常见的推断错误，而摘要连小鼠总数都没有出现。

## 二、模型与表型：DCM 的判定依据缺席

HFD 加 STZ 是 2 型糖尿病模型，不是自发性 DCM 模型。摘要未提任何心功能证据（超声 LVEF 或舒张功能、心重体重比、心肌病理与纤维化定量），也未给成模时间、血糖与体重数据。以"糖尿病 + 心脏"直接称 diabetic cardiomyopathy，缺一个必要的表型锚点。

## 三、分析链的参数与统计全部缺席

流程为聚类 → RNA velocity → 拟时序 → CellChat。摘要未给 QC 阈值（nFeature、percent.mt）、doublet 去除、批次整合方法、聚类分辨率与亚群标志物。RNA velocity 依赖剪接/未剪接计数，建库方式未交代，而 velocity 在细胞数少的亚群上方向极不稳定。摘要通篇无一个 p 值、FDR 或效应量，"显著上调/减少"没有统计支撑。

## 四、"驱动"所需的功能证据未见

"PDK4 upregulation as a key driver of metabolic reprogramming, leading to impaired cell migration"——摘要只呈现表达差异与迁移受损的并置，未提 PDK4 敲低、过表达或抑制剂（如 DCA）的回复实验，也未提迁移实验的定量方式与组间比较。没有干预实验，driver 一词无依据。

## 摘要未交代

小鼠只数与分组、细胞数与 QC 参数、聚类分辨率与 LEC 定义标志物、RNA velocity 与 CellChat 的输入与检验、统计方法与 FDR、GEO 编号——均无法核实（需全文）。

DeepSeek
