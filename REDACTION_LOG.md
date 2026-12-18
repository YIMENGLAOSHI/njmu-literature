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
