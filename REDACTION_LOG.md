# 脱敏记录（REDACTION_LOG）

逐文件记录。每次入库前新增一行；未脱敏的文件也要写 `none`，便于审计。

| date | path | location | field | action | reviewer |
|---|---|---|---|---|---|
| 2026-12-18 | - | - | - | 骨架初始化，无文件入库 | - |

字段说明：

- `path`：仓库内相对路径
- `location`：页码（PDF）/行号（CSV/JSON 字段路径）
- `field`：phone / email / id_number / student_id / address / patient_name / patient_id /
  admission_no / exact_date / other
- `action`：`removed` | `masked` | `replaced` | `none` | `deferred`
- `reviewer`：执行人

`deferred` 表示无法可靠脱敏、已暂缓入库，须同时在 `reports/` 说明原因。

## 2026-12-19 入库前批量脱敏

对 `metadata/`、`reports/`、`critiques/`、`profile/`、`roster/` 下的文本产物做 PII 扫描与替换，逐文件状态见 `PROVENANCE.csv` 的 `redaction` 列（`masked` / `none`）。

| date | path | location | field | action | reviewer |
|---|---|---|---|---|---|
| 2026-12-19 | metadata/*.jsonl | 字符串内 | email / phone | masked（21,607 处邮箱、308 处手机号，替换为 `[email-redacted]` / `[phone-redacted]`） | automated-scan |
| 2026-12-19 | reports/、critiques/、profile/、roster/ | 字符串内 | email / phone | masked（同上批次内一并处理） | automated-scan |
| 2026-12-19 | papers/oa/**/*.pdf | 全文 | - | none（已发表全文原样入库，未追加任何联系方式） | automated-scan |

说明：`papers/oa/**/*.pdf` 为期刊/平台发布的开放获取全文，作者联系方式存在于原文中，属原出版物内容；本仓未新增、未整理、未导出任何联系方式。
| 2026-12-19 | metadata/、critiques/（第 8 批判批新增） | 字符串内 | email / phone | masked（14 处邮箱、3 处手机号） | automated-scan |
| 2026-12-19 | metadata/、critiques/（第 9 批判批新增） | 字符串内 | email / phone | masked（14 处邮箱、4 处手机号） | automated-scan |
| 2026-12-19 | metadata/、critiques/（第 10 批判批新增） | 字符串内 | email / phone | masked（17 处邮箱、2 处手机号） | automated-scan |
| 2026-12-19 | papers/oa/**/*.pdf（538 个，含补录 7 个） | 全文原件 | 无（保持原文） | source-pdf-unmodified：PDF 不二次加工、不打码、不删页；脱敏只作用于本次生成的 CSV/JSONL | DeepSeek |
2026-12-19|papers/_quarantine/*.pdf|DOI 回验不一致|doi|moved_to_quarantine|DeepSeek
