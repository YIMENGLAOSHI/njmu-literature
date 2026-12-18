# 单细胞转录组揭示外周血 T 细胞—血小板聚集体对冠状动脉易损斑块的诊断价值（*Journal of Cardiovascular Translational Research*，2026）

证据基础：全文（*Journal of Cardiovascular Translational Research*，2026;19:6；DOI: 10.1007/s12265-025-10723-x）

## 第三遍：写作、报告规范与可复现性

### 摘要第一行的语法就该被拦下

标题 "Single-cell Transcriptomic Profiling Reveals **Diagnostic of** T Cell-platelet Aggregates"，reveal 后缺宾语中心词，应为 "the diagnostic value of"；摘要 "TPAs are critically involved in VPs formation"（L30）中 VPs 作定语仍带复数，"TPA subpopulations"（L159）与正文单数用法混用。这类错误在 copy-editing 阶段应被清除，出现在一篇有六位通讯/共同作者的论文里，说明校样环节并未真正通读。

### 与自身质控条件直接冲突的数字

方法规定每细胞检出基因数 200–5000（L204），结果却写"an average of 28,246 genes detected per cell"（L388–390）。人类蛋白编码基因总数约两万，该数字既超过基因组基因数，也超过作者自己设定的上筛阈值，几乎可以确定是"每细胞 UMI/reads 数"或"总检出基因数"的笔误。这句话紧接在样本量描述之后，是读者判断数据质量的第一入口，必须更正。

### 三种口径并存的簇结果

关于哪些 T 亚簇在 VP 中升高，正文给了三个互不相同的答案：Fig. 2c 列出 8 个簇（C0/2/8/11/15/17/18/20）富集；正文说"only PBMC_C11, PBMC_C15 and PBMC_C18 ... significantly increased"（L456–459）；两句之后又说"only PBMC_C18 was significantly increased"（L462–463，BayesPrism）。三处分别对应 Fisher 富集、样本比例检验与去卷积，口径不同本可理解，但行文未作任何区分，读者只会读到自相矛盾。同样，"六名 VP 样本"与"三名患者"的混用贯穿全文（Fig. 1 图注 L285–287 与 Methods L165–167）。

### 图注、方法与正文的统计标签不一致

Fig. 1g 图注写 "Student's t-test"，Methods 的 CIBERSORT 段落也写 t 检验（L251–252），而总方法段只承认 Wilcoxon（L355–357）；Fig. 2d 图注又是 Wilcoxon。三个检验名指向同一组图，审稿与读者都无法确定哪个是真的。此外 Fig. 1g 的结论是 CD8⁺ T 升高，正文却概括为"T cells play a pivotal role"（L442–443），把亚型层面的结果上推到细胞大类。

### 伦理：事后补办与"通用知情同意"

最需要被追问的是这一段："The study did not have a specific ethical approval number. However, to formally validate the ethical compliance of this work for publication, we have now obtained an Official Ethical Approval Certification ... specifically for this research project. Furthermore, we confirm that general informed consent was obtained from all patients at the time of admission. This practice was in line with the hospital's standard operating procedures."（L871–879）三点问题：审批在投稿后补办；"general consent at admission"是住院通用同意，不覆盖本研究对血样做单细胞测序与数据上传；样本已存入 OMIX 公共库（OMIX011998，L855–861）而同意范围未相应扩展。这属于合规性缺陷，不是文字瑕疵。

### 可复现性：数据半开放，代码不开放

加分项是单细胞原始数据存入了国家生物信息中心 OMIX 并给预览链接，公共数据集编号（GSE139324、GSE149689、GSE202625、GSE59867、GSE62646）齐备。减分项是"custom analysis code ... available from the corresponding author upon reasonable request"（L861–863）：本文结论依赖 CCA 整合参数、hdWGCNA metacell 设置、三算法交集与 nomogram 阈值，这些都无法从文字复算。至少应托管可执行脚本与随机种子。

### 表格与参考文献的成品度不足

Table 1 把五个基因的训练集与测试集 AUC、特异度、灵敏度、阈值排在一行，跨两组数据的列没有任何纵向分隔或表头换行，"0.828 (0.755–0.902)"与"0.974 (0.934–1)"相邻出现，读者极易把 GSE62646 的 RPL23 读成训练集结果；测试集仅 42 例，AUC 上限触到 1.000，表注也未提示样本量。参考文献从第 40 条起出现整行只剩编号的断行（L946–949），作者单位的星号与数字编号在首页交错排版（L44–90），这些都属于排版层面可以避免的信息损耗。

### 无法核实（需补充材料）

Table S1 的患者与对照基线及用药、Table S3 的模块通路、Fig. S1 的批次评估、Fig. S4 的多疾病特异性结果，以及更正后的每细胞基因数，均无法核实。

DeepSeek
