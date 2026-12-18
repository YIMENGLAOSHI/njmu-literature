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
| 个人联系方式（手机/私人邮箱/住址） | **不收** | 名册入库前删除 |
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

- **名册**：个人联系方式直接删除，只保留姓名、职称、院系、研究方向等公开职务信息。
- **PDF**：若 PII 可可靠遮盖（文字层与图像层均处理），遮盖后入库，并在
  [REDACTION_LOG.md](REDACTION_LOG.md) 记录文件、页码、字段、动作。
- **无法可靠遮盖**：暂缓入库并报告，**不得带 PII 提交**。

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
