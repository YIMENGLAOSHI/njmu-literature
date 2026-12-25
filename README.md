# njmu-literature-ready

> [!NOTE]
> **📌 仓库状态** · 🟢 活跃 · `HTML` · 最近推送 2026-12-24 · 提交历史见 [commits](https://github.com/YIMENGLAOSHI/njmu-literature/commits/main) · **医学与生命科学**
> 🏠 [账户主页](https://github.com/YIMENGLAOSHI) ｜ 🗂 [全目录 garden-index](https://github.com/YIMENGLAOSHI/garden-index) ｜ 📜 [运营登记 garden-registry](https://github.com/YIMENGLAOSHI/garden-registry)

> 本仓库为独立私有文献研究仓，内容永不与其他仓库混同：不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用仅以只读链接/DOI 形式出现。


南京医科大学师资名册（`../njmu-faculty`）对应的论文采集、全文与批判产物。

- 权利与许可：[RIGHTS.md](RIGHTS.md)
- 数据口径：[DATA_POLICY.md](DATA_POLICY.md)
- 仓库边界：[ISOLATION.md](ISOLATION.md)
- 逐文件登记：`PROVENANCE.csv`（PDF 含 sha256）


## 当前进度（2026-12-19）

| 项目 | 数值 |
|---|---|
| 名册 | 4,174 条 / 3,831 人 / 22 个单位 |
| 论文元数据 | 20,853 篇（OA 11,031、付费墙 9,822） |
| OA 全文 | 531 个 PDF，1.66 GiB，全部通过 %PDF 头与 SHA-256 校验 |
| 批判 | 280 篇，每篇 3 遍 + verdict |
| 代表作清单 | 6,730 条（2,761 位教师） |
| 登记 | `PROVENANCE.csv` 覆盖 1,987 个文件 |

## 目录

```
roster/            roster.csv（UTF-8 BOM，Excel 可直接打开）、roster.jsonl
metadata/
  papers.jsonl     论文元数据（每行一篇），字段见下
  author_matches.jsonl  每位教师的匹配结论与证据（单位串、科室、ORCID、样例论文）
  person_papers.jsonl   人-论文链路明细（含 strong 标记、原始单位串）
  oa_failures.csv      OA 下载失败清单（doi、原因）
  representatives.jsonl  代表作清单（教师×论文，含选取理由与作者位次）
papers/oa/{年}/     已通过 %PDF 头与 SHA-256 校验的 OA 全文
papers/other/       非 OA（付费墙）论文：只留元数据，不落文件
reports/
  harvest_report.md       总报告（精度、数量、失败分布、体积与分批计划）
  calibration_report.md   50 人校准报告
  calibration_review.csv  50 人逐条复核表（含人工判定与依据）
  calibration_sample.jsonl 校准样本原始证据
  critique_pilot_report.md 批判阶段报告（试点 + 首批，自检与共性发现）
critiques/
  <paper_id>/pass1.md     第一遍：研究方法与统计
  <paper_id>/pass2.md     第二遍：证据强度与结论边界
  <paper_id>/pass3.md     第三遍：写作、报告规范与可复现性
  <paper_id>/verdict.md   汇总：三条核心问题、可信度评级、引用建议、无法核实清单
  index.md                已完成批判的索引（含评级与结论）
  .state.json             断点状态（已完成 paper_id）
  _texts/<paper_id>.txt   批判所用文本（首行 7 行元数据：SOURCE/PEER_REVIEWED/TITLE/JOURNAL/DOI/AFFILIATIONS/MATCHED）
  _batches/batch_NN.json  批次清单
profile/
  profile.md              三级画像总览（单位 → 科室 → 教师）
  hospital_metrics.csv    单位层指标
  department_metrics.csv  科室层指标
  person_metrics.csv      教师层指标（发文量、年份分布、OA 比例、Top 期刊/合作者）
scripts/              采集、匹配、下载、批判、画像、PROVENANCE 生成脚本
PROVENANCE.csv        逐文件登记：path、kind、sha256、bytes、DOI/URL、license、
                      redistributable、peer_reviewed、batch
.work/               中间缓存（Europe PMC 原始库、Unpaywall 缓存、下载台账），可删除；
                     删掉后重跑 `harvest_epmc.py` 会重新抓取，`download_oa.py` 会失去断点记录
```

## papers.jsonl 字段

| 字段 | 说明 |
|---|---|
| doi / pmid / pmcid | 论文标识，缺失为 null |
| title / journal / year | 题名、期刊、出版年 |
| authors | 作者名列表（Europe PMC authorString 拆分） |
| affiliations | 命中教师在该论文中的单位串（最多 8 条原文） |
| oa_status | `oa` / `closed` |
| access | `oa`（可下载全文）/ `paywalled`（仅元数据） |
| license | 记录中声明的许可（如 `cc by`） |
| redistributable | `yes`（CC 系列许可且已下载）/ `no` |
| peer_reviewed | `true` / `false` / `unknown`；判定依据见 `peer_reviewed_basis`（DOI 前缀、平台名、有无 PMID/PMCID、全文页眉声明） |
| source_url | DOI 链接，缺 DOI 时回落到 Europe PMC |
| pdf_path / sha256 / pdf_bytes / pdf_source_url | 已下载全文的相对路径、校验值、字节数、下载来源 |
| matched_persons | 命中的教师（姓名、单位、科室、置信度、匹配方法、证据位） |

## 口径

- 检索：Europe PMC `AFF:"Nanjing Medical University"`，2016–2026；Europe PMC 含全部 PubMed/MEDLINE 记录。
- 匹配：中文姓名转拼音 → 与作者姓氏/名比对 → 再用**单位英文串**与**科室英文串**确认，压同名误配。
- 全文：只取 OA（Unpaywall / Europe PMC 给出的 OA 定位）；**付费墙与 Sci-Hub 一律不碰**，付费墙论文 `access=paywalled`、`redistributable=no`。
- 只收录“高/中置信 + 强证据链”的论文，低置信链路保留在 `person_papers.jsonl` 供人工复核，不进 `papers.jsonl`。

## 更新方法

```bash
python scrape/lit/harvest_epmc.py     # 增量重跑（按年分片，可断点续跑）
python scrape/lit/match.py
python scrape/lit/build_papers.py
python scrape/lit/download_oa.py --limit-files 200 --limit-mb 650
python scrape/lit/finalize.py
python scrape/lit/report.py
python scrape/lit/calibration_report.py
python scrape/lit/profile.py                  # 三级画像骨架（含批判要点并入）
python scrape/lit/representatives.py          # 代表作选取（每人 2–3 篇）
python scrape/lit/build_texts.py --file pids.txt --batch batch12   # 文本供给：批量从 PDF 生成 _texts（批判前置步骤）
python scrape/lit/critique_batch.py --size 30 --queue reps --strategy balanced   # 代表作批判批次
python scrape/lit/critique_check.py           # 批次自检（齐全/重复度/标注/末尾）
python scrape/lit/critique_index.py           # 汇总批判、更新 index 与状态
```

## 文本供给（批判前置步骤）

- 每一批批判开工前，先按候选 pid 清单跑一次 `scripts/build_texts.py`，把文本一次性备齐，避免逐篇卡住。
- 正文一律来自已下载 PDF（`pdftotext`），保留分页符；PDF 缺失或提取不足 800 字符时写 `SOURCE: pdf-extract-failed` 并留空正文，**不得用题名或摘要臆测内容**。
- 头部固定 7 行（SOURCE / PEER_REVIEWED / TITLE / JOURNAL / DOI / AFFILIATIONS / MATCHED），与既有 `_texts` 一致；入库前抹掉邮箱与手机号。
- 每批输出 `reports/text_supply_<batch>.json` 清单，逐篇记录 source / 页数 / 字节数 / doc_type；`doc_type=correction`（勘误、Corrigendum）应替换出批判队列，不要当作研究论文批判。
- `critique_batch.py` 已直接调用同一函数，缺文本时会自动补齐同类格式。

## 批判阶段口径

- 每篇论文 3 遍独立批判，分别侧重**方法/统计**、**证据与结论边界**、**写作与可复现性**，三遍各自成文、互不重复；`verdict.md` 只做汇总与评级。
- 只有摘要的论文一律标注"非全文批判（仅摘要+元数据）"，不得冒充全文；文本未载明的内容标"无法核实"。
- 所有批判文件末尾单独一行 `DeepSeek`。
- 批判由模型生成，涉及具体数字的结论须回原文复核后再对外使用。

## 不可核验教师清单

入口：[reports/unverifiable_faculty.csv](reports/unverifiable_faculty.csv)、[reports/unverifiable_faculty.md](reports/unverifiable_faculty.md)。

**这是可核验性状态记录，不是对人的指控。** 检索不到论文证据不等于当事人存在任何学术或品行问题，也不构成对其学术能力的判断；清单只用于提示人工复核，任何对外表述都不应把它当作负面评价。

- 字段：`roster_id, school, department, name, reason_code, reason_detail, reasoning, inference_basis, inference_confidence, evidence, checked_sources, checked_date, match_confidence`
- `reasoning` 四步推理链（查了什么 / 看到什么 / 排除了什么 / 结论），结合职称、导师身份、研究方向、单位类型与同科室对照
- `inference_confidence`：high 有字段支撑的直接归因；medium 属合理推断；low 明确标注“证据不足，仅提示复核”
- `reason_code` 固定枚举：`no_index_found / ambiguous_name / no_affiliation_match / roster_unverified / source_blocked / roster_parse_suspect`
- `reasoning` 为 2–4 句推理链，含查询串、命中数、排除项与结论，可逐条复核
- 生成脚本：`scripts/build_unverifiable.py`

## 明确声明

- 名册本身不完整（第一附属医院等 5 家单位官网不可达），本产物的“论文归属”只覆盖名册中的人，不代表学校全部论文。
- 匹配存在同名误配风险，校准样本显示高/中置信层准确率 96.7%，**不建议直接用于个人考核、职称等强判断场景**。
