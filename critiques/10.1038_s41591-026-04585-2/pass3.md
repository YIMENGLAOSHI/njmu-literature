# Large-scale whole-genome sequencing reveals the landscape and health implications of de novo mutations（大规模全基因组测序揭示新发突变图谱与健康意义）· Nature Medicine · 2026
证据基础：全文

## 一、数字自洽（少数可核且确实做对的地方）
7,947−84−12=7,851；7,851×3+477=24,030；7,374+477×2=8,328；7,374+477=7,851。四个关键数字互相闭合，Methods 中"24,318 名参与者"与质控后 24,030 的差额也能由 84 与 12 个家系的剔除解释。在万级样本的组学论文中，这种可复算性并不常见，应予肯定。

## 二、预注册与分析计划
全文检索 protocol、preregist、registered 均无命中，说明没有可核的预注册或注册号。Methods, p.6 称把初筛显著的 ART 参数带入"a prespecified multivariable model"，但同一段又说明这些参数来自"preliminary screening analyses"——先筛后定，与 prespecified 的通常含义冲突。在没有注册号的情况下，读者无法判断分析路径是预设还是事后形成，也无法排除选择性报告；这是本文在报告规范上最实质的缺陷，且不因刊物层级而减免。

## 三、数据可得性
个体变异 VCF 为受控访问（GVM001081，需向 JBC 数据访问委员会提交申请与伦理批件，2–4 周反馈）；去标识个体计数存于 omicsmirror，但明确注明"subject to regulations of the Ministry of Science and Technology"，对境外复现者构成实质门槛。Source Data 随文提供图表底数，属加分项；然而作者未说明是否公开最小可复现数据集（如去标识分层汇总表、分析用派生变量字典），这使"可复现"停留在原则声明层面。

## 四、代码与版本
代码置于 GitHub（NMUEPI/JBC_DNM），无版本标签、无 DOI、无容器或环境锁定文件；正文只给 R 3.6.1 与 mediation 4.5.0、MatchIt。auto-sklearn、BLAT、GIAB、COSMIC、AlphaMissense、ClinVar 的版本与发布日期均缺失，随机种子未报告。对依赖随机森林过滤与签名拟合的分析，这些恰是复现的关键参数。

## 五、报告瑕疵
标题下"Fucntion evaluation of DNMs"与 Methods 中"polymerse chain reaction"两处拼写错误；"delayed neurocognitive development"的操作性定义（Bayley-III 筛查使用哪些域、切点如何设定）在 Methods 中未给出，只列出五个域，结局因此不可复现。另有多处关键 n 推给 Source Data（如 Fig.4b 各 ART 操作分层人数），正文仅给 ART 1,782 与自然妊娠 5,592。

## 六、利益冲突与同行评审
利益冲突声明为"no competing interests"，资助为政府项目并声明资助方无角色，形式上合规；但作者多来自生殖医学中心，研究直接涉及 ART 安全性，宜补充非财务利益声明（如临床职责与发表压力）。同行评审透明度较好：致谢两位具名审稿人且声明"Peer reviewer reports are available"（p.12），这是同类刊物中的优点，但不能用于抵消上述缺陷。

DeepSeek
