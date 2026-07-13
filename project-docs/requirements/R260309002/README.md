---
需求编号: R260309002
任务名称: Excel 数据源权限不再同步至 Oracle 修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/10 14:46
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - a3f3e543
updated: 2026-07-13
关联Change:
  - CHG-010
---
# R260309002 - Excel 数据源权限不再同步至 Oracle 修复
## 任务描述
删除数据源表里权限的时候，列权限随之删除；同时修复 Excel 数据源设置权限会同步到 Oracle 侧的问题（编辑/管理权限属于 DataEase 资源级授权，不应同步到 Excel 对应的 Oracle 存储），以及修复 Excel 没法设置权限问题。
## 背景
`SysAuthDrShareServiceImpl` 在处理 `edit_perm` 时：①权限合并沿用"只升不降"策略导致无法降级；②更新时额外 `upsertPermAuthByMode` 到 Oracle 镜像（`resolveOracleDatasourceIdForExcelOrThrow` + `buildMergedOracleMirrorShare`），使 Excel 权限错误同步到 Oracle。
## 目标
- `edit_perm` 以本次选择值为准（不再"只升不降"合并）。
- 编辑/管理权限不同步到 Oracle 镜像，仅更新 DataEase 侧。
- 修复 Excel 无法设置权限（列权限随主权限清理）。
## 设计方案
- `edit_perm`/`all_perm` 分支：`authDetails = share.getAuthDetails()`（以本次选择为准）。
- `updatePermAuth` 类方法：移除 Oracle 镜像同步分支，仅 `return upsertPermAuthByMode(dataResourceId, sysAuthDrShare, "edit_perm")`。
- 删除数据源表权限时级联清理列权限（`cleanupColumnPermissionsForTableRuleChange`）。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010）
- `edit_perm`/`all_perm`：`authDetails = share.getAuthDetails()`（注释明确"以本次选择值为准，不能沿用只升不降合并"）。
- 更新逻辑：删除 `resolveOracleDatasourceIdForExcelOrThrow` / `buildMergedOracleMirrorShare` 的 Oracle 镜像同步，仅 `upsertPermAuthByMode(dataResourceId, …, "edit_perm")`。
- 表权限变更时调用 `cleanupColumnPermissionsForTableRuleChange` 清理列权限。
## 实现记录
> 以下基于 `git show a3f3e543`（commit message：修复 excel 权限同步到 oracle + excel 无法设置权限，作者 czl，2026-03-12）的真实改动：
- `SysAuthDrShareServiceImpl.java`：`edit_perm` 改为 `authDetails = share.getAuthDetails()`；`updatePermAuth` 移除 Oracle 镜像同步，仅更新 DataEase 侧权限。
## 测试与验收
- Excel 数据源设置/编辑权限：不再同步到 Oracle 侧。
- 降级权限（如管理→查看）生效。
- 删除数据源表权限：列权限随之清理。
- 回归：普通数据源行列权限正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
