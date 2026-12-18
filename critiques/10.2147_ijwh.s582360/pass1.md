# 女性盆腔炎性疾病的全球与区域负担（1990–2021）及至 2046 年的预测：2021 年全球疾病负担研究结果｜International Journal of Women's Health，2026

证据基础：全文

## 第一遍：方法与统计

### 一、EAPC 只有一句话的方法，却承担全文核心判断

Methods 的 Statistical Analysis 第 2 段写 "The EAPC value was calculated using a linear regression model"，此外再无交代：因变量是 log(ASR) 还是 ASR 本身、自变量是否只含年份、回归是否按年份加权、95% CI 由系数标准误换算还是重抽样得到、是否检验过 log 线性。这一点不是洁癖：全球 ASPR 的 EAPC 是 −0.02（95% CI −0.07 至 0.02），等价于"无变化"，而 Results 第 1 段却写 "demonstrated an upward trend, escalating from 12.73 to 13.38"。区间估计与两个端点值被当成两种证据并列使用，方法节没有给读者判断该信哪一个的凭据。

### 二、"层次聚类"与"四级分类"不是同一件事

Methods 说"基于 EAPC 做 hierarchical cluster analysis"，把 54 个 GBD 区域归为显著上升、轻度上升、基本稳定或轻度下降、显著下降四类。两步在逻辑上不衔接：聚类是无监督分组，输出树与簇；"显著/轻度"是依据 EAPC 及其 CI 的阈值切分。文中未给距离度量（欧氏或相关）、连接方式（Ward 或 complete）、簇数如何确定（碎石图或轮廓系数），也未定义"显著"是否指 CI 不含 0。Results 与 Figure S3 直接呈现四类结果，读者无法复现分组规则，也无法判断"14 个区域显著下降"是否为阈值产物。

### 三、预测模型的取舍没有任何量化依据

Methods-Data Sources 末段承认同时用了 Nordpred APC 与 BAPC，随后写 "the BAPC showed better prediction performance than the APC model. Consequently, we retained the superior predictions from the BAPC while excluding those from the APC"。这是全文最需要数字的一处，却一个数字也没有：无 RMSE/MAE、无留出年份回测、无交叉验证、无拟合优度比较。以"性能更好"为由弃用一条模型链，等于把模型选择变成不可复核的作者判断。更值得注意的是不确定性报告的方向反了：所有观测值都带 95% UI，而 2046 年预测给出 1,562,383.47 例与 222,677.99 例 YLDs，精确到小数点后两位，无任何预测区间。此外未交代人口方案来源、是否按年龄组递推、对 ASPR 未来走势的假设。

### 四、疾病定义与"患病"口径需澄清

Methods 写 PID 取 ICD-10 N70–N77。该区间含 N75（前庭大腺疾病）、N76（阴道与女阴其他炎症）、N77（女阴阴道溃疡），均属下生殖道，与文中反复给出的上生殖道定义（子宫内膜炎、输卵管炎、输卵管卵巢脓肿、盆腔腹膜炎）不符；GBD 对 PID 的建模口径是否严格等于 N70–N74，文中未核。同时 prevalence 与 incidence 混用：Abstract Results 与 Discussion 均出现 "stable incidence rates (ASR)"，而实际提取并报告的只有患病数与 YLDs，全文未出现任何发病估计。在迁延性疾病中两者不可互换，因为这一处措辞直接决定"负担上升"的解读方向。

### 五、统计节其余缺口

"P < 0.05 considered statistically significant" 是全文唯一的多重性表述，而 Table 1 并列 204 个国家与 54 个区域的 EAPC，无任何校正。全文宣称评估 "cross-national disparities" 与 "health inequalities" 并引 WHO 不平等监测手册，却未计算 slope index of inequality、concentration index 或任何不平等指标，属"声明的方法未落地"。Figure 4 图注写 "by sex"，而研究人群为女性且正文无性别分层分析，需核原图。

DeepSeek
