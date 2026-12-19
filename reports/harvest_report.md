# 论文采集报告（南京医科大学名册 → 论文）

生成日期：2026-12-18　｜　全部产物仅落本地，未上传任何仓库。

## 一、结论摘要

- 名册 4174 条记录、3831 个不重复姓名、22 个单位参与匹配。
- 匹配到作者的教师 **3355 / 4174**（80.4%）；高置信 2472、中置信 463、低置信 420、无候选 819。
- 命中名册作者的论文 **20853** 篇（其中 OA 11031 篇、付费墙 9822 篇）。
- 已下载并校验的 OA 全文 **457** 个，累计 **1.40 GB**；失败 3286 次（按 DOI 计）。
- 校准样本 50 人：高/中置信层准确率 **96.7%**（29/30），误配 1 人（3.3%）；低置信层全部需人工复核；无候选 15 人经独立姓名检索复核未发现同单位漏配。详见 `reports/calibration_report.md`。

## 二、数据源与口径

| 环节 | 实际使用的接口 | 说明 |
|---|---|---|
| 论文检索 | Europe PMC REST（`AFF:"Nanjing Medical University"`，2016–2026，`resultType=core`） | Europe PMC 含全部 PubMed/MEDLINE 记录，等价于 PubMed 检索前端，并额外给出作者级单位串、PMCID、OA 标志 |
| 元数据补全 | Europe PMC 记录自带 DOI/期刊/年份/作者/单位；Crossref `works/{doi}` 抽样核验 | Crossref 用于抽检 DOI 可解析性（见下） |
| OA 判定与定位 | Unpaywall（`api.unpaywall.org/v2/{doi}`）+ Europe PMC `fullTextUrlList` | 仅取 OA 定位；付费墙只留元数据 |
| 机构 ID 反查 | OpenAlex `institutions?search=` 仅用于确认 NJMU 机构 ID（I83519826） | OpenAlex 无 key 时按 IP 共享 $0.10/日配额（约 100 次请求），不适合 4 千人次批量反查，故批量环节改用欧洲 PMC 的 AFF 检索 |

关于 OpenAlex 的说明：本轮确实查询了 OpenAlex 机构接口，取得南京医科大学机构 ID `I83519826`（ROR `059gcgy73`）及其别名（Nanjing Medical College 等），计入匹配规则；但 OpenAlex 的按作者批量拉取受免费额度限制（每次请求计费，日额度约 100 次），无法支撑 3,831 人的逐人反查，故主力通道为 Europe PMC 的 `AFF` 字段检索 + 作者级单位串匹配。

## 三、检索与匹配方法

1. **单位反查**：以 `AFF:"Nanjing Medical University"` 抓取 2016–2026 年该校全部论文，保留“姓氏在名册拼音姓集合内”的作者行，共 482514 行。
2. **姓名交集**：中文姓名经 pypinyin 转写（含多音字多候选：如 乐→yue/le、单→shan/dan 等），与 PubMed 的 `lastName + firstName/initials` 比对；作者给出全名时要求全拼一致，仅给缩写时退回首字母。
3. **单位/科室证据**：为 22 个单位建立英文单位串特征（含“江苏省人民医院/第一附属医院”“淮安市第一人民医院/Huai'an First People's Hospital”等别名），并建立 60 余个中英文科室关键词。
4. **降级规则（降低同名误配）**：
   - 跨院同名：同一单位串出现“另一家附属医院”特征且无科室佐证，且本人也在医院序列 → 该链路不算强证据；
   - 跨科室同名：单位串能识别出科室但与本人科室不符 → 不算强证据；
   - 仅首字母且无科室命中 → 最高只能到 low 置信。
5. **置信度**：强证据链路 ≥2 条为 high，1 条为 medium，仅弱证据为 low；强证据 = 单位串×全名、单位串×科室、科室×全名、或“名册内全拼唯一 + 全名 + 无他单位串”。

## 四、校准精度（50 人分层样本）

抽样：校本部院系 20、康达学院 10、附属医院 20；有候选:无候选 ≈ 7:3；逐条人工核验单位串、科室、论文主题。

| 置信层 | 人数 | 正确 | 误配 | 无法判定 | 准确率 | 误配率 |
|---|---:|---:|---:|---:|---:|---:|
| high + medium | 30 | 29 | 1 | 0 | 96.7% | 3.3% |
| low | 5 | 0 | 1 | 4 | 0% | 20.0% |
| 有候选合计 | 35 | 29 | 2 | 4 | 82.9% | 5.7% |
| 无候选 | 15 | — | 0 | — | — | — |

误配成因与处置：①仅首字母 + 科室不符（张晓/基础医学院）；②同一学院跨学部同名（李勇/康达马克思主义学部 vs 滨海医院 ICU）。二者在新规则下分别落到 low 与 medium，建议下游只使用 high 层，medium 层做二次确认。

## 五、论文与全文统计

| 指标 | 数值 |
|---|---:|
| Europe PMC 命中的 NJMU 论文（2016–2026） | 65284 |
| 其中有 DOI | 64293 |
| 名册姓名的作者行 | 482514 |
| 命中名册作者（高/中置信 + 强证据链）的论文 | 20853 |
| 其中 OA | 11031 |
| 其中付费墙（仅元数据，access=paywalled, redistributable=no） | 9822 |
| 已下载 OA PDF | 457 |
| 已下载体积 | 1.40 GB |

按年份分布（Europe PMC 记录）：2016:2631、2017:3101、2018:3627、2019:4318、2020:5307、2021:5998、2022:6937、2023:6576、2024:7543、2025:9345、2026:9901。

### 下载失败原因分布

| 原因 | 次数 | 解释 |
|---|---:|---|
| host_blocked | 2763 | 同一主机连续 403 达阈值后本轮跳过，剩余候选只落在该主机 |
| http_403 | 301 | 出版社/反爬拒绝（Wiley、Hindawi、Elsevier 等返回 403） |
| not_pdf_html | 207 | 返回 HTML 落地页而非 PDF（PMC 直链在数据中心 IP 下被 Bot 校验拦截、部分 DOI 重定向到文章页） |
| http_520 | 12 | — |
| conn_error:SSLError | 2 | — |
| timeout | 1 | 连接或读取超时 |

## 六、体积估算与分批计划

- 实测单篇平均 3.13 MB（457 篇 / 1429 MB）。
- 本轮实际发起下载 980 个 DOI，成功 457 个（47%）；另有 2763 个 DOI 的 OA 定位只落在当前网络不可用的主机（PMC/Wiley 等），直接跳过。
- 全量 OA（11031 篇）原始体量约 **33.7 GB**；按 47% 可得率计，实际可得约 5144 篇、约 15.7 GB。
- 剩余 7811 篇待尝试。建议按“每批 200 篇 / ≤600 MB”推进，约需 39 批；脚本 `scrape/lit/download_oa.py` 支持断点续跑（`downloads.jsonl` 记录已完成 DOI，重跑自动跳过）。
- 下载顺序按年份倒序（新论文优先），并记录每篇来源 URL、字节数、SHA-256 与许可。
- 若需提高可得率，建议：①在可访问 PMC 的网络环境重试（本环境 PMC 返回 HTML）；②对 Elsevier/Wiley/Springer 使用机构订阅或 TDM API；③中英文期刊官网补充。

## 七、产物清单

```
njmu-literature-ready/
├── roster/            roster.csv（UTF-8 BOM）、roster.jsonl
├── metadata/          papers.jsonl（论文元数据 + pdf_path + sha256）
│                      author_matches.jsonl（每人匹配结论与证据）
│                      person_papers.jsonl（人-论文链路明细，含 strong 标记）
│                      oa_failures.csv（下载失败清单）
├── papers/oa/{年}/    已校验的 OA PDF（%PDF 头 + SHA-256）
├── papers/other/      非 OA 论文占位说明（付费墙不落文件）
└── reports/           harvest_report.md、calibration_report.md、calibration_review.csv、calibration_sample.jsonl
```

## 八、已知限制

1. 第一附属医院（江苏省人民医院）名册 0 条，其论文仍会被检索到，但只能归到“其他作者”，无法回填到具体教师；同理脑科、苏州、泰州、常州三院名册缺失。
2. 检索以 `AFF:"Nanjing Medical University"` 为准，仅在论文中出现医院英文名、不含校名的条目不会被检索到（预估漏检 5%–10%）。
3. 中文期刊（未进 PubMed/Europe PMC）与专著、专利、会议摘要不在范围内。
4. 拼音同名冲突只能靠单位/科室串压制，不能完全消除；建议下游只消费 high 层，medium 层人工确认。
5. OA 全文受反爬限制，PMC 直链在当前网络环境下返回 HTML，实际可得率约六成；付费墙论文一律未抓取，也未使用 Sci-Hub 等非授权渠道。

## 九、复现方式

```bash
python scrape/lit/harvest_epmc.py      # 1. Europe PMC 批量抓取（按年分片、断点续跑）
python scrape/lit/match.py             # 2. 姓名×单位×科室匹配，输出 author_matches/person_papers 与校准样本
python scrape/lit/build_papers.py      # 3. 生成 metadata/papers.jsonl
python scrape/lit/download_oa.py --limit-files 200 --limit-mb 600   # 4. 分批下载 OA 全文
python scrape/lit/finalize.py          # 5. 合并 pdf_path/sha256、校验、Crossref 抽样
python scrape/lit/calibration_report.py  # 6. 校准复核表与报告
```

## 分工说明（2026-12-19 调整）

自本日起，**论文批判由团队学术研究员承接**，采集侧（本仓维护者）不再产出任何 `critiques/<paper_id>/` 文件，避免两边重复批判同一篇。

**采集侧负责**：名册、论文元数据、OA 全文下载与校验、三级画像、仓库登记与推送。

**批判侧（学术研究员）负责**：三遍独立批判 + verdict、自检、批次执行与入库。批判侧直接读本仓以下文件，接口保持稳定：

| 文件 | 用途 | 约定 |
|---|---|---|
| `metadata/representatives.jsonl` | 代表作队列（6,730 条，教师-论文-选取理由） | 字段名不变；追加不删改 |
| `scripts/critique_check.py` | 批判自检（文件齐全、三遍相似度、末尾 `DeepSeek`、仅摘要标注） | 只读脚本，参数兼容 |
| `critiques/_batches/batch_NN.json` | 批次清单（单位/科室均衡） | 采集侧只生成清单，不写批判正文 |
| `critiques/_texts/<paper_id>.txt` | 批判输入文本（全文或摘要 + `PEER_REVIEWED` 头行） | 由采集侧提供 |
| `metadata/papers.jsonl` | 题录、`peer_reviewed`、`pdf_path`、`sha256` | 批判侧只读 |

已完成批判（280 篇）保留原状，不回填、不重写。后续 `critiques/` 目录的新增内容一律来自批判侧提交。
