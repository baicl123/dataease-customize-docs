# 项目记忆

## 分支关系
- `develop` 和 `dev-vs-v2.10.7` 代码完全相同。dev-vs-v2.10.7 只是多了 study-docs 和 study-tmp-docs 两个目录。
- 开发时当前 checkout 的是 dev-vs-v2.10.7 分支，分析代码直接读本地文件即可，不需要 git show。

## project-docs 文档库
- 位置：`~/workspace/notes/dataease-customize/project-docs/`，git 仓库 `git@github.com:baicl123/dataease-customize-docs.git`（main 分支）。
- 需求编号复用腾讯文档需求ID：`R+8位数字`（如 R24102301 = R+24年10月23日+01序号）。CHG-XXX 已废弃。
- 腾讯文档源：`数据查询系统-事项跟踪` → `todo_20260709` sheet（file_id=eRwGRHXBlkbA, sheet_id=BB08J2）。只读，专人维护。
- 需求一个目录 `requirements/<RXXXXXX>/`，README.md 含 frontmatter（id/title/status/system/module/category/priority/commits/created/updated）。
- 双清单自动生成：`python3 project-docs/scripts/gen_index.py` 扫 frontmatter → CHANGE_LOG.md（已投产）+ TODO_LIST.md（计划中/开发中/SIT测试/UAT测试）。忽略状态不入清单。
- frontmatter status 取值：已投产/计划中/开发中/SIT测试/UAT测试/忽略。
- 权限分析报告：`architecture/permission-analysis.md`（迁自 permission-changes-analysis-p0.md，含 CHG↔R 映射附录）。
