# MetabHub：整合血浆核磁共振代谢组学的介导分析、疾病预测与风险分层平台（Nucleic Acids Research，2026）

证据基础：**非全文批判（仅摘要+元数据）**

## 一、可用性评估：摘要里完全没有

作为以"web-based resource"定位的论文，摘要未提供任何可用性证据：没有用户测试或任务完成率，没有 SUS 得分，没有响应时间与并发指标，也未说明检索是否支持批量查询。它只给了网址与五个模块名。功能清单不等于可用性。

## 二、基准数据集：全部缺失

预测部分用了惩罚逻辑回归、XGBoost、LightGBM 与多层感知机，但摘要未出现任何基准数据集、留出集或外部验证队列（如 Estonian Biobank、China Kadoorie Biobank、INTERVAL），因此无法判断模型在 UK Biobank 之外是否成立。对代谢组学尤其关键的是平台一致性：UKB 用 Nightingale 靶向 NMR 面板，平台又允许"user-uploaded profiles"，若用户数据来自其他厂商或不同面板版本，输入分布会偏移，摘要未见跨平台校准或缺失指标处理的说明。

## 三、与既有工具的比较是否公平

摘要称"existing resources typically address metabolite–disease associations, metabolite quantitative trait loci, or prediction separately"，却未点名任何被比较对象（MetaboAnalyst、IEU OpenGWAS、GWAS Catalog、MetaboLights 或 Nightingale 自带资源），也未给比较维度与检索条件。这是无对照的自我定位：以"整合"为卖点，再以"别人不整合"为差距，赛道由作者单方设定。

## 四、人群与结局的边界

364 795 人全为欧洲裔，UKB 自身存在健康志愿者偏倚，随访约 14 年间的竞争风险（死亡）处理未述。57 种疾病事件数跨度极大，罕见结局的模型与 Cox 分层在小子样下不稳定；性别分层把样本一分为二，摘要未报效能变化。

## 五、结论边界

末句"support mechanistic discovery and metabolomics-informed precision prevention"含两项承诺：机制发现与精准预防。前者最多支持"识别出统计学中介路径"，后者需外部验证与临床效用评价（决策曲线、净重分类）。就摘要而言，二者均未落地。

## 六、摘要未交代项（逐条）

- 可用性/性能测试与用户评估：无法核实（需全文）
- 基准数据集与外部验证队列：无法核实（需全文）
- 对照工具名单与比较维度：无法核实（需全文）
- 跨平台输入的可比性与缺失处理：无法核实（需全文）
- 竞争风险处理与随访定义：无法核实（需全文）
- 临床效用评价（决策曲线、NRI）：无法核实（需全文）

DeepSeek
