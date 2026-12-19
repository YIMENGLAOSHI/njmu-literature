# 数据政策（DATA_POLICY）

本仓为 **private** 文献研究仓，只做内部研究使用；私有状态不等于可以忽略版权与隐私。

## 1. 收录范围

| 类型 | 是否收录 | 说明 |
|---|---|---|
| 公开论文元数据（题名/作者/期刊/DOI/年份） | 收 | 含 `source_url` |
| 开放获取（OA）全文 | 收 | 许可必须允许再分发 |
| 作者自存档 / 机构库全文 | 收 | 按原始许可，`access=author_self_archive` |
| 付费墙全文 | **不收** | 仅登记元数据，`access=paywalled`、`redistributable=no` |
| 仅本地授权的文件（内部资料/未授权扫描） | **不收** | 不设“仅本地”目录 |
| 个人联系方式（手机/私人邮箱/住址） | **不收**（我们生成的表格） | 名册与元数据入库前脱敏；PDF 原文不改 |
| 患者姓名/病历号/住院号/检查图像 | **不收** | 与本研究无关，一律拒绝 |

## 2. 每条记录的必备字段

论文元数据（`metadata/*.json`）与 [PROVENANCE.csv](PROVENANCE.csv) 必须包含：

- `source_url`：可点开的原始地址（DOI 链接或机构库页面）
- `license`：如 `CC-BY-4.0`、`CC-BY-NC-4.0`、`publisher-specific`、`all-rights-reserved`
- `access`：`oa` | `author_self_archive` | `paywalled`
- `redistributable`：`yes` | `no`
- `added_date`：入库日期（`YYYY-MM-DD`）

缺任一字段的记录不得入库。

## 3. 入库前隐私清理（强制）

对每个待入库文件跑 PII 扫描，至少覆盖：

1. 手机号（中国大陆 11 位）
2. 私人邮箱（非机构通用邮箱）
3. 身份证号 / 学号 / 工号
4. 住址与具体门牌
5. 患者姓名、患者 ID、住院号、就诊号
6. 精确出生日期等可识别个人身份的日期

处置规则：

- **名册/元数据**：个人联系方式直接删除或替换占位符，只保留姓名、职称、院系、研究方向等公开职务信息。
- **PDF 全文**：按原文入库，**不二次加工、不打码、不删页**；`PROVENANCE.csv` 的 `redaction` 统一写 `source-pdf-unmodified`。
- **PDF 不因隐私顾虑暂扣**：早期因脱敏顾虑被排除的全文一律补录，`batch` 记为 `backfill-01`。
- 付费墙论文我们本来就没有原文，不得通过非授权渠道补取。

## 4. 版权与许可

- 付费墙 / 非 OA 全文不得冒充 OA；`RIGHTS.md` 中标注 `access=paywalled`、`redistributable=no`。
- 许可不明时按 `redistributable=no` 处理，只留元数据。
- 许可允许再分发（CC-BY 等）时，保留原始署名与许可声明。
- 权利人撤回请求：24 小时内移除对应文件与全文，保留元数据与撤回记录。

## 5. 大文件

- 单文件 > 10 MB 走 Git LFS（`.gitattributes` 已配置 `*.pdf filter=lfs`）。
- LFS 配额不足时分批提交，并在 `reports/` 记录批次；**不强推**。

## 6. 提交前自检

```bash
python scripts/check_isolation.py    # 隔离与溯源覆盖
```

并在 `REDACTION_LOG.md`、`PROVENANCE.csv` 中补齐本次新增文件。

## 8. 本项目具体口径（njmu-literature-ready）

- 名册：学校/学院/医院官网公开师资页，`role=clinician` 不臆断教学身份；同名标 `possible_duplicate` 不合并。
- 检索：Europe PMC `AFF:"Nanjing Medical University"`，2016–2026；匹配为"单位反查 → 与名册姓名求交"，只保留 high/medium。
- 全文：PMC / DOAJ / OpenAlex `best_oa_location` / Unpaywall；付费墙只留元数据（`access=paywalled`、`redistributable=no`）。
- 版本：`peer_reviewed` 取 true/false/unknown，依据 DOI 前缀、平台名、有无 PMID/PMCID、全文页眉与版式声明；所据全文为预印本版时记 false 并在 `peer_reviewed_basis` 说明。
- 批判：每篇三遍独立成文（方法/统计、证据与结论边界、写作与可复现性），`verdict.md` 汇总；仅摘要者标注"非全文批判"；无法核实逐条列出；文件末行 `DeepSeek`。
- 已知边界：第一附属医院（江苏省人民医院）等 5 家单位官网不可达，名册为 0 条；未接入 JCR/中科院分区。
