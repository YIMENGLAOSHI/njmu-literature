# BTNL9 抑制肺腺癌进展，并与肿瘤免疫微环境重塑及线粒体代谢重编程相关（BTNL9 suppresses lung adenocarcinoma progression and is associated with tumor immune microenvironment remodeling and mitochondrial metabolic reprogramming）

*Frontiers in Immunology*，2026 年（17:1989697）

证据基础：全文

## 证据由四块拼成，强度极不均衡

全文的证据链为：公共数据（TCGA bulk；GSA HRA001130 单细胞，268,471 个细胞、25 例、4 个病理期）、6 对临床组织（Western blot 与 IHC）、A549 与 PC9 过表达细胞（集落、划痕、Transwell）、C57BL/6 皮下 LLC 模型（每组 n=4）加 PC9 的 RNA 测序。四块证据的方法学严谨度差异极大，而结论的措辞按最强的一块写。

## 生信部分：生存分析缺少基本报告

TCGA 部分以 BTNL9 表达中位数二分，用 Kaplan–Meier 与 log-rank 比较总生存（方法"Bioinformatics"节第 1 段）。全文未给风险比与 95%CI、未给各组例数与事件数、未给随访时间，也未做多因素 Cox（未校正分期、年龄、性别、吸烟）。而 BTNL9 表达本身与病理分期相关（图 1D），因此"低表达预后差"与"低表达者分期更晚"无法分离。TIMER2.0 的免疫浸润相关同样只报方向与星号，未报相关系数与校正方式。

## 单细胞：QC 阈值的写法与常规相反

方法写"Cells with more than 200 and fewer than 6,000 detected genes (nFeature_RNA), fewer than 20,000 total UMI counts (nCount_RNA), and a mitochondrial gene percentage below 5% were retained"。按字面理解，保留的是 nCount<20,000 的细胞，即把高 UMI 细胞剔除，与常规（如 nCount>500 或 1,000 以上才保留）方向相反。这可能是笔误，但若按字面执行，将系统性丢失高质量细胞并改变亚群构成，必须核对。此外未报告 25 例样本间的整合与批次校正方法（未提 Harmony、CCA 或 RPCA），未报告各亚群的标记基因表，resolution 0.5 之外的聚类参数亦未完整给出。

## 拟时序：用定义推导结论

结果第 2 段称"normal-like EC populations"位于轨迹起点、BTNL9 在其后下降，但"正常样"表型本身是由 HIF1A、HSPG2、ANGPT2、MMP2、CTGF、NOTCH1 这组血管生成基因的表达模式定义的。先按基因集把某群细胞定义为"正常样"，再观察该群 BTNL9 较高，属于用定义推导结论。文中未报告拟时序算法（monocle／slingshot）、root 设定依据与分支检验。

## 体内实验：n=4 且疗效未量化

小鼠在瘤体积约 100 mm³ 时"randomly allocated"分为 PBS、空载病毒、Btnl9 病毒三组，每组 n=4；两次瘤内注射（间隔 3 天，50 mL／瘤／次），末次注射后 7 天处死（方法"In vivo tumor model"节）。随机化仅一句话，无随机方法、无盲法、无排除标准、无人道终点、无样本量估算（局限第 5 条承认"absence of an a priori power calculation"）。疗效证据只有代表性大体照片（图 3C），无瘤重或瘤体积的量化与统计；唯一的量化是 6 个炎症基因的 qPCR（图 3D，one-way ANOVA 加 Tukey，*p<0.05）。"an apparent reduction in tumor size"（结果第 4 段）是全段唯一的疗效表述。

## 细胞实验与统计细节

统计段称所有实验"no fewer than three independent biological replicates"，但图 4、图 5 的图注未标 n，集落计数与划痕宽度均由 ImageJ 人工测量，未报随机视野数与阅片盲法。两独立组用非配对 t 检验，未做正态性与方差齐性检验；n=3 时这些前提本无法检验。跨图（图 3D、6E、6F）的多重比较未统一校正，"约 60%"的集落抑制率未在正文给出均值、标准差与对应统计量。

## 关键试剂的特异性未建立

全文的起点结论——"BTNL9 在 LUAD 组织中表达降低"——依赖自制抗体：以 pGEX-6P-1 表达的 GST-BTNL9(112–768) 片段免疫小鼠制备多克隆抗体（方法"Antibodies"节），用于 Western blot 与 IHC。文中没有敲低／敲除验证、没有与商品化抗体的互证、没有抗原预吸附对照，IHC 也未说明阴性对照设置。检测工具的特异性未建立，蛋白层面的核心结论就只能算"待确认"。

## RNA 测序

测序仅用 PC9 一个细胞系，未报重复数、建库试剂盒、测序平台与 reads 数；差异分析用 edgeR，阈值 |log2FC|>1 且校正 P<0.05，得 407 个差异基因（223 上调、184 下调）。由 KEGG"氧化磷酸化最显著"直接过渡到"线粒体代谢重编程"机制，缺少 GSEA、通路活性评分或任何呼吸功能测量。

DeepSeek
