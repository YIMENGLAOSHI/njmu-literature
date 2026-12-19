# 沙格列汀对 1 型糖尿病患者血糖波动与 β 细胞功能的异质性效应：多中心随机试验（Heterogeneous effect of saxagliptin on glucose fluctuation and β-cell function in T1DM: a multicentre, randomised trial）· Nutrition & Diabetes · 2026
证据基础：全文

## 一、主要终点只有 62% 的人有数据

每组随机 92 例、完成 24 周者 159 例（86%），但 Table 2（PDF 第 5 页）的 CGMS 分母是基线 74/69、24 周 57/57。也就是说，主要终点 MAGE 在 24 周时每组仅 57 例、合计 114 例（62%），有 45 名完成试验者没有可用的 24 周 CGMS。统计节声明"primary, secondary analyses were based on the full analysis set and included all randomised patients"（PDF 第 3 页），与表内分母直接冲突；全文未交代缺失机制、未做插补、未做缺失敏感性分析，也未说明为何完成者缺 CGMS。

## 二、"协方差模式模型"在表里找不到对应

方法写变化值用"covariance pattern model，以治疗为分类变量、基线值为协变量"（PDF 第 3 页），即基线校正的协方差分析。但 Table 2 只给基线与 24 周的均值±SD 及一个 p 值，没有校正后的组间差值、没有 95%CI、没有检验统计量与自由度；表注也只写"Data are presented as the mean ± SD"。读者无法判断 p 值出自 ANCOVA、t 检验还是秩和检验，也无法核对效应量。终点定义是"变化值"，报告却是两个时点的横断面均值，二者不等价。

## 三、3.33 这个常数：删失值被当成实测值

Table 1 的 FCP 写作 90.10 (3.33, 116.55)、C-peptide180 写作 78.92 (3.33, 309.7)，Table 4 中两组的 FCP、C-peptidemax、ΔCP120、ΔCP180 下四分位几乎全部是 3.33（PDF 第 5–6 页），Fig. 3 亦然。同一数值在所有组、所有时点稳定重现，说明低于检测限的 C 肽被统一替换为 3.33 pmol/L，而非按删失数据分析。后果有两重：其一，所有 C 肽类统计量（含四分位数与秩和检验）都被这一常数扭曲，大量并列值会削弱检验效能并制造不稳定的 p 值；其二，分层分析的切点"FCP ≤3.33 pmol/L"恰好等于这个替换值（Table 3），等于用插补常数当临床界值。

## 四、p=0.040 的实质差值是 0.03 pmol/L

β 细胞功能的主要阳性结果是 C-peptidemax 变化：SAXA 组 0.00（−38.96, 7.16）、CONT 组 −0.03（−106.56, 5.66）pmol/L，p=0.04（Table 4）。两组中位数相差 0.03 pmol/L，远低于 C 肽检测的常规分析灵敏度，且中位变化本身为零；p 值来自分布形状差异而非中心位置差异。在这种量级上报告"组间差异显著"，需要报告效应量与 CI，而全文没有。

## 五、效能假设与观察尺度不是一个量级

统计节写"80% power to detect a 1.0 mmol/L difference…assuming a standard deviation of change from baseline MAGE of 2.23%"（PDF 第 3 页），差值与标准差的单位混用（mmol/L 对 %）。按 Table 3 观察到的变化值 SD 约 2.2–3.2 计算，57 例/组在 80% 效能下只能检出约 1.5 mmol/L 的差异；实际观察到的组间差为 0.06 mmol/L。该试验对小于 1 mmol/L 的效应没有判别力，因而只能支持"未检出差异"，不能支持"无差异"。

## 六、中心与基因：两个该校正的地方都没校正

六个中心入组 80/28/28/20/16/12 例，随机"按中心分层"（PDF 第 2 页），但所有模型均无中心项，也未按中心做敏感性分析；12 例的中心在 1:1 分层随机下几乎不可能平衡。SNP 部分仅 100 例（每组 50），对 GLP1R、PCSK1、DPP4、GCG、GIP 等多基因多位点做logistic 回归，未报告多重比较校正、未报告最小等位基因频率与哈迪–温伯格平衡、也未报告基因型填补质量，p=0.048 的 rs6233 落在极易被选择偏倚吞没的区间。

DeepSeek
