# Application of Metal Implant 16-Bit Imaging: New Technique in Radiotherapy（金属植入物 16 位成像：放疗新技术）｜Technology in Cancer Research & Treatment，2017
证据基础：**非全文批判（仅摘要+元数据）**

## 第三遍：写作、报告规范与可复现性

### 一、摘要体例合规，信息密度不足

Objective/Methods/Results/Conclusion 四段式，符合 2017 年该刊体例。问题在配比：Methods 仅三句，未说明"比较的是什么"（12 位、16 位、revised 16 位三者各自的技术含义），Results 只给两个百分比，Conclusion 的量化内容与 Results 不对应。摘要未给样本量（几个体模、几套计划）、未给任何区间估计，读者无法判断效应稳定性。若受字数限制，也应保留"每个材料各 n 层/各 n 个 ROI"这类关键量。

### 二、术语三套并行

同一条目在摘要内以 "computed tomography number"、"computed tomography value"、"Hounsfield unit (HU)" 三种写法出现；"16-bit imaging technology"（重建位深）与 "revised 16-bit image"（后处理产物）混用，未区分；"cupping artifacts" 加了引号却未定义，读者不知其指金属伪影中的杯状暗区还是射束硬化导致的 CT 值下沉。术语不统一直接影响方法的可读性。

### 三、图表与补充材料

摘要未引用任何图表，图表结构无法核实（需全文）。就此题而言，至少应有一张"HU-密度标定曲线"和一张"金属棒下游剂量剖面"叠图，否则"校正有效"只能凭文字相信。

### 四、可复现性：核心是算法，却没有算法

本文的贡献实质上是一个 Matlab 后处理脚本，属"方法即成果"。但既无代码、无伪码，也无参数表与数据可得性声明。按当代期刊标准，这类工作应随文提供校正流程说明与标定数据。缺此，他人无法重建 revised 16-bit 图像，也就无法验证 15.9% 与 42.7%。

### 五、规范性缺项汇总

统计方法段落：无法核实（需全文）；数据可得性声明：无法核实（需全文）；伦理审批：体模研究通常无需，摘要未说明属正常；利益冲突与资助：无法核实（需全文）。

## 归属核验

本文单位仅列 "Second People's Hospital of Changzhou, Nanjing Medical University"（南京医科大学附属常州第二人民医院），研究内容为放疗物理/CT 成像，与匹配作者标注的单位"马克思主义学院/习近平新时代中国特色社会主义思想概论教研室"在学科与科室上完全不重叠。这属于明显的归属不符，可能是同名不同人，也可能是匹配表登记错误。建议人工核对作者全名、ORCID 与教研室人员名单后再认定；在此之前不宜计入其业绩清单。

DeepSeek
