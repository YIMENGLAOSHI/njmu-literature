# pass3 · 写作、报告规范与可复现性

**题名**：Psoriasis and psoriasiform inflammation exacerbate respiratory infections in humans and mice
**证据基础：非全文批判（仅摘要+元数据）**
**期刊**：iScience ｜ **年份**：2026 ｜ **DOI**：10.1016/j.isci.2026.118444

## 一、方法清单式摘要的通病

摘要第二句把五种方法串成一串名词："large-scale population cohorts (NHANES, UK Biobank), linkage disequilibrium score regression, Mendelian randomization, Bayesian colocalization, and an imiquimod-induced psoriasiform mouse model"（摘要 Methods 段）。这是典型的清单式写法：读者知道做了什么，却不知道每一环的样本量、参数与结果。方法被当作资历展示，而非可评估的程序。

## 二、零数字

全摘要无 OR、HR、r_g、PP.H4、CFU 差异倍数中的任何一项（摘要 Results 段）。iScience 对摘要字数限制较宽，通常允许放入关键数值，因此这不是篇幅所迫，而是取舍失当。后果是可核验性归零：读者无法判断"higher prevalence"是 5% 还是 50%，也无法与既有文献的量级比较。

## 三、遗传学报告规范

孟德尔随机化应按 STROBE-MR 报告：工具变量数目与强度（F 统计量）、主要方法（IVW、MR-Egger、加权中位数）、异质性（Cochran Q）、水平多效性（Egger 截距、MR-PRESSO）、方向性（Steiger）。摘要一项未报。共定位应给 PP.H4 与区域窗口，亦缺。变异层面给了 rs 号，但未给效应等位基因、等位基因频率与所用 GWAS 的样本量，跨族群外推受限。

## 四、缩写与术语

TYK2 之外的 REL-DT、ACOXL 未展开全称，也未说明 REL-DT 与 REL 的关系；LDSC、MR、IMQ 属行内常识但宜首现定义。题名 "psoriasiform inflammation" 与正文 "IMQ-induced" 的对应关系可更明确——前者指人类疾病的类银屑病炎症，后者是小鼠模型，两个层次混用容易让读者误以为动物模型即是人类疾病。

## 五、题名与证据层级

"In humans and mice" 把人类与小鼠放在平行位置，实际人类一侧是观察性关联与遗传相关，小鼠一侧是实验性加重。更准确的写法是 "association in humans and exacerbation in mice"，一字之差，证据层级的诚实度不同。

## 六、数据可得性与伦理

UK Biobank 属受控访问，应给申请编号；NHANES 公开；MR 所用 GWAS 应给数据源标识（如 IEU OpenGWAS ID）；分析代码宜公开。摘要均未提，无法核实（需全文）。动物实验需伦理批号、菌株来源与生物安全等级，同样缺失。

## 七、总评

选题与设计思路是本文的强项，写作层面则把最强的东西藏在了正文里。摘要若要配得上结论，至少需要三个效应量与两句限定；否则读者只能凭信任接受"exacerbate"。

DeepSeek
