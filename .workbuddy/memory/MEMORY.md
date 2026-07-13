# 项目记忆

## 分支关系
- `develop` 和 `dev-vs-v2.10.7` 代码完全相同。dev-vs-v2.10.7 只是多了 study-docs 和 study-tmp-docs 两个目录。
- 开发时当前 checkout 的是 dev-vs-v2.10.7 分支，分析代码直接读本地文件即可，不需要 git show。

## project-docs 文档库
- 位置：`~/workspace/notes/dataease-customize/project-docs/`，git 仓库 `git@github.com:baicl123/dataease-customize-docs.git`（main 分支）。
- 需求编号复用腾讯文档需求ID：`R+8位数字`（如 R24102301 = R+24年10月23日+01序号）。CHG-XXX 已废弃。
- 腾讯文档源：`数据查询系统-事项跟踪` → `todo` sheet（file_id=DZVJ3R1JIWEJsa2JB, sheet_id=BB08J2）。只读，专人维护。⚠️ 旧文档/记忆曾误写为 `todo_20260709`，真实 sheet 名是 `todo`。
- 需求一个目录 `requirements/<RXXXXXX>/`，README.md 含 frontmatter。**模板用中文键**（需求编号/任务名称/任务状态/系统/功能模块/任务分类/优先级/登记人/登记日期/开发跟进人/测试跟进人/commit-id/投产日期/updated），另含扩展键 `关联Change`(硬匹配)、`推断Change`(软匹配)。gen_index.py 已增强：同时支持中/英文键、多行 YAML 列表、`待投产`归入 TODO。
- 双清单自动生成：`python3 project-docs/scripts/gen_index.py` 扫 frontmatter → CHANGE_LOG.md（已投产）+ TODO_LIST.md（计划中/开发中/SIT测试/UAT测试/待投产）。忽略状态不入清单。
- frontmatter status 取值：已投产/计划中/开发中/SIT测试/UAT测试/忽略；非标准 `待投产`(保留字面→TODO)、空状态(归一为计划中)。

## 交叉核对方法论（需求 ↔ 代码）
- 文档与 study-docs 各自独立维护，关联键是 **commit id**。桥接方式：文档 commit → `git diff-tree --no-commit-id --name-only -r <hash>` 取实际文件 → `study-docs/inventory.tsv` 的 `path→change_ids` 映射到 CHG-NNN（源码是唯一真理）。
- ⚠️ `inventory.tsv` 的 `commits` 列只存范围端点（`a..b`），**非完整 commit 索引**，不能直接用其 commits 与文档 commit 做字符串匹配（实测零交集）。必须用 git 仓库本体（`/Users/white/workspace/code/projects/v2`）桥接。
- 软匹配：文档 `功能模块` → study-docs `module` 启发式映射（数据源→datasource、数据集→dataset/-permission、仪表板/数据大屏→visualization、工作台/门户→frontend-views/menu、模板→backend-official-other/frontend-chart、若依→sys-user-role-menu/backend-*、AI→backend-modify-other；DataEase/v1 过宽泛不参与）。
- 工作脚本在 `project-docs/.work/`：clean_todo.py / crosscheck.py / gen_requirements.py / gen_report.py / validate.py（可重跑）。
- 权限分析报告：`architecture/permission-analysis.md`（迁自 permission-changes-analysis-p0.md，含 CHG↔R 映射附录）。

## 需求 README 生成方法论（v2，用户 2026-07-10 更新）
- 数据源：`来自腾讯文档.csv`（用户导出，系统=BI 共 418 行=416 唯一 ID；R25110604/R260116009 各 2 行→合并）。**不读腾讯文档在线**。
- 逐条人工处理（**禁止脚本批量生成内容**），每个需求目录 `requirements/<RXXXXXX>/` 一个 README.md + 可选 api.md/db.sql/review.md。
- 处理流程（用户口径）：
  1. (3.1) 有 commit → `~/workspace/code/projects/v2` 下 `git show`/`git cat-file` **验证 commit 真实性**并取改动。
  2. (3.2) 基于 commit 做代码分析。
  3. (3.3) 去 `study-docs` 找匹配 Change（**仅"已投产"状态需求才做 3.3**）。
  4. **(3.4, 新增)**：回到 `~/workspace/code/projects/v2` 真实代码，**核实以上分析并补全修改点（数据库/前端/后端/API）**——即使无 commit 也要尽量源码检索定位。
  5. (3.5) 合并汇总输出。
  6. (3.6) README 必须参照 `requirements/_template/README.md` 结构。
- **输出约束**：requirements 下内容**不得外链引用 study-docs**，须把 study-docs 结论**分析、验证、融合、写入**正文（关联Change 仅在 frontmatter 作匹配键）。
- README 章节（模板）：frontmatter(中文键) / 任务描述 / 背景 / 目标 / 设计方案 / 数据库设计 / API设计 / 前端设计 / 后端设计 / 实现记录 / 测试与验收 / Review记录 / 参考资料。
- 口径要点：关联Change 仅保留**硬匹配**（commit 实证 + hunk/文件级比对），剔除旧批量版噪声软匹配；冲突/缺失 commit **如实标注待核实**，不臆造。
- git 工作目录不跨 Bash 命令保持，git 命令须显式 `cd ~/workspace/code/projects/v2 &&`。
- ⚠️ 误判纠正案例：R25103112 的 commit `32ca5b05f` 完整 diff 显示 `DatasetDataManage.java` 确有"列顺序与SQL一致"修复（buildPreviewData/buildFieldName），非单纯 i18n；仅看 commit message 会误判为冲突。务必看完整 diff。
