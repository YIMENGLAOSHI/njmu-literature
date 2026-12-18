# njmu-literature

> 本仓库为独立私有文献研究仓，内容永不与其他仓库混同：不共享数据、不复制其他仓库的文件、不设 submodule、不共用凭据或发布流程；跨仓引用仅以只读链接/DOI 形式出现。

南京医科大学、康达学院及直属附属医院文献研究：师资名册、论文元数据与开放获取全文索引。

## 状态

骨架阶段：目录、政策与检查脚本已就位，**尚未入库任何实际论文**。批次数据到位后按
[DATA_POLICY.md](DATA_POLICY.md) 逐文件清理与登记后提交。

## 范围

- 机构：南京医科大学、康达学院及其直属附属医院。
- 对象：公开师资名册（仅职务/研究方向等公开信息）、论文元数据、开放获取（OA）或作者自存档全文。
- 不含：付费墙全文、仅本地授权文件、个人联系方式、患者级数据。

## 目录

| 路径 | 内容 |
|---|---|
| `roster/` | 师资名册（已脱敏：不含个人联系方式） |
| `metadata/` | 论文元数据（JSON/CSV，每篇一条记录） |
| `papers/oa/` | 开放获取全文（PDF） |
| `papers/other/` | 作者自存档等非 OA 但可再分发的全文 |
| `scripts/` | 抓取、清洗、脱敏与检查脚本 |
| `reports/` | 统计与质量报告 |
| `snapshots/` | 抓取快照（原始响应/校验和） |

## 政策入口

- [DATA_POLICY.md](DATA_POLICY.md)：收录边界、必备字段、隐私清理、撤回机制
- [RIGHTS.md](RIGHTS.md)：`access` / `redistributable` 判据与版权口径
- [ISOLATION.md](ISOLATION.md)：仓库隔离规则与例外审批
- [REDACTION_LOG.md](REDACTION_LOG.md)：逐文件脱敏记录
- [PROVENANCE.csv](PROVENANCE.csv)：每个入库文件的来源与许可（一行一文件）

## 检查

```bash
python scripts/check_isolation.py      # 手动检查：无 submodule、remote 只有 origin、PROVENANCE 覆盖齐全
```

CI 会在 push 时执行同一脚本；仓库为 private，不公开、不建 public mirror。
