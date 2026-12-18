# 仓库隔离规则（ISOLATION）

本仓为**独立私有**文献研究仓，与任何其他仓库（含同一账号下的其他项目）保持硬隔离。

## 1. 硬规则

1. 不共享数据：不把本仓文件同步到其他仓库，也不从其他仓库拉取文件进来。
2. 不复制文件：跨仓引用只允许**只读链接或 DOI**，不允许拷贝正文、表格、PDF。
3. 不设 submodule：仓库中不得出现 `.gitmodules`。
4. 不共用凭据：不把 token/密钥写入 `.git/config`、文件或 CI 变量；推送只在命令级临时使用。
5. 不共用发布流程：不与其他仓库共享 GitHub Actions、Pages、Release 流程；本仓不发布产物。
6. 不建 public mirror：本仓永久 private，不设公开镜像或 fork。

## 2. 允许的跨仓引用方式

| 方式 | 示例 | 是否允许 |
|---|---|---|
| 只读 URL 链接 | 论文 DOI、机构库页面 | 允许 |
| DOI 文本 | `10.xxxx/xxxxx` | 允许 |
| 本仓内相对链接 | `../metadata/foo.json` | 允许 |
| 复制其他仓文件内容 | 粘贴表格/正文/PDF | **禁止** |
| git submodule / subtree | `.gitmodules` | **禁止** |
| 直接读取其他仓的本地路径 | `../other-repo/...` | **禁止** |

## 3. 例外审批

确需例外（例如必须引用某仓的字典文件）时，须先在本文件追加记录，字段齐全才可执行：

| 字段 | 说明 |
|---|---|
| 原因 | 为什么不能改用链接 |
| 范围 | 涉及的文件/字段，精确到路径 |
| 负责人 | 审批人姓名或账号 |
| 日期 | `YYYY-MM-DD` |
| 复核 | 复核人；例外默认 90 天后复核 |

### 已批准的例外

（暂无）

## 4. 自动检查

`scripts/check_isolation.py` 检查：

- `.gitmodules` 不存在
- git remote 只有 `origin`
- `PROVENANCE.csv` 覆盖 `roster/`、`metadata/`、`papers/` 下所有文件（`.gitkeep` 除外）

CI 在 push 时运行该脚本；本地可手动执行。

## 5. 本项目已记录的例外（用户批准）

| 字段 | 内容 |
|---|---|
| 原因 | 免费 LFS 额度仅 1 GB，全量 OA 全文约 13 GB，无法用 LFS 承载 |
| 范围 | `papers/oa/**/*.pdf`（全部 PDF 以普通二进制文件入库） |
| 负责人 | 用户（一梦老师团队）明示 |
| 日期 | 2026-12-19 |
| 复核 | 每 90 天复核一次存储占用；如需回退到 LFS，须先清理历史或改用 Release |

实现：`.gitattributes` 写 `*.pdf -filter -text -diff -merge`，`git check-attr filter` 对 PDF 返回 `unset`，仓库不安装 git-lfs。
