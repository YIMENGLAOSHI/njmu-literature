# 版权与再分发口径（RIGHTS）

| access | 含义 | redistributable | 本仓可存全文 |
|---|---|---|---|
| `oa` | 开放获取（CC-BY / CC0 / 出版商 OA） | `yes`（许可允许时） | 可，存 `papers/oa/` |
| `author_self_archive` | 作者自存档 / 机构库 | 按原始许可，通常 `yes` | 可，存 `papers/other/` |
| `paywalled` | 付费墙 / 订阅内容 | `no` | **否**，只存元数据 |

## 规则

1. 付费墙内容不得标注为 `oa`，不得以“内部研究”为理由存全文。
2. `license` 必须取自原始页面；无法确认时写 `unknown` 且 `redistributable=no`。
3. CC-BY 系列须保留作者署名、许可版本与原始链接。
4. 权利人撤回：24 小时内删除全文，保留元数据并在 `reports/` 记录撤回时间与依据。
5. LFS 中的 PDF 与普通文件适用同一规则；删除时同步清理 LFS 对象引用。

## 记录位置

- 逐文件：`PROVENANCE.csv`（`license`、`access`、`redaction` 列）
- 逐篇论文：`metadata/*.json` 中同名四个字段
