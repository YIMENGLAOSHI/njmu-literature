# Oxford 分类（MEST-C）中的节段性肾小球硬化亚分类可改进国际 IgA 肾病预测工具（*Journal of Clinical Medicine*，2026）
证据基础：全文（*Journal of Clinical Medicine*，2026;15:4036；DOI: 10.3390/jcm15114036）

## 第三遍：写作、报告规范与可复现性

### 对照 TRIPOD 清单，模型报告的关键条目缺席

TRIPOD 要求交代：研究对象与结局的纳排流程与人数、缺失数据的比例与处理、模型建立的完整过程（变量筛选、系数、收缩）、模型性能的评价方式（表观/内部/外部）、以及模型的可用形式。本文只满足了最后一项的部分（表 2 给出了线性预测式）。前四项均缺：没有流程图与筛查人数，没有缺失数据说明（只在排除标准里写"incomplete baseline data"），没有说明 NOS+Adh+ 是否经过任何变量筛选，也没有明确标注 0.808 属表观性能而非验证性能。全文未提及 TRIPOD，也未附清单。

### 表 2 的公式本身排版有误，且变量定义不明

CLIN-PATH 的式子印作"LP = −0.0323 × (Age − 37.3)] − [0.0567 × (eGFR − 72.5)] + [0.6351 × (M − 0.39)] + [0.7452 × (T − 0.53)"，方括号不成对；M 与 T 是否为 0/1 指示变量、0.39 与 0.53 是否为该队列的均值（中心化常数），均未说明。改良 IIgAN-PT 式中的"RASB"与正文的"RAAS inhibitor"是否为同一变量亦未统一。这些是一份预测模型最需要精确的部分，任何读者按此式复算都会得到不同结果。

### 主要终点在正文与图表之间发生了替换

方法定义主要终点为 MAKEs（死亡、起始肾脏替代、eGFR 下降 50%，共 77 例）。表 3、表 4、表 5、图 2、图 3、图 4、图 5 均基于该终点。但图 6 与表 6 的标题改为"predicting ESRD at 5 years"，总 AUC 为 0.821（0.771–0.872），与表 3 的 C=0.808 不是同一个终点（ESRD 仅 39 例）。正文第 3.7 节只说"subgroup ROC curves"，未提示终点已变。以 ESRD 为结局时事件数减半、AUC 通常更高，两组数字不可混用。

### 讨论中的 NRI 标签互串

同一段先写"improved risk stratification mainly among non-event patients (NRI events = 0.163, 95% CI: 0.130 to 0.196)"，紧接着写"while slightly reducing the correct classification of patients who actually experienced adverse outcomes (NRI events = −0.038, 95% CI: −0.151 to 0.058)"。两个数字都被标为"NRI events"，但表 4 明确前者属 nonevents、后者属 events。语义上作者显然知道区别（"non-event patients"），标签却写错，这类错误直接改变读者对模型价值的判断。

### 表 1 的统计量混用，部分百分比无法复原

表 1 在同一张表中混排中位数（四分位间距）与均值±标准差，只在表注笼统说明"Data are presented as median (Q1, Q3), mean ± standard deviation, or count (percentage)"，未逐格标注；例如本队列的 eGFR 写作 102.1（74–116.8），而 IIgAN-PT 队列的年龄写作 35.6（28.2–45.4）、CLINPATH 的年龄写作 36.5 ± 12.0。按列头人数直接折算也出现不一致：CLINPATH 列 n=934，而 M1 233 例标为 38.5%（233/934=24.9%）、E1 202 例标为 33.3%，说明该列百分比的分母与该列人数不同，表注未交代。

### 伦理与知情同意的表述相互牵强

回顾性队列跨 2014 年 1 月至 2019 年 12 月，伦理批准日期为 2024 年 12 月 17 日（No. 2024-SR-1037），Informed Consent Statement 写"Written informed consent has been obtained from the patients to publish this paper"。对五至十年前已结束随访的患者逐一补签发表同意，实际操作上难以成立，通常应申请豁免或仅用去标识数据。文中未说明是豁免、事后同意还是前瞻性同意，这一处需要明确。

### 数据可得性与模型可移植性

Data Availability 写"All data generated during these studies are included in the text, figures, and tables"，而个体数据、建模脚本、模型对象（含基线生存 0.94384 与各系数）均未提供，补充材料只有两张 ROC 图。对一个声称"provide a more accurate prognostic risk estimation"的工具，最低要求是给出可直接调用的完整公式与基线生存函数，并说明缺失变量的替代规则（例如无 race 项时如何使用）。

### 无法核实（需补充材料）

筛查与排除的具体人数；缺失变量比例；NOS+Adh+ 的判读一致性；ΔC 的区间估计方法（表 4 中 0.033（0.020–0.047）宽仅 0.027，远窄于两模型 C 指数各自的区间宽度）；伦理审批对回顾性数据的具体授权形式；表 1 各列百分比的分母。

DeepSeek
