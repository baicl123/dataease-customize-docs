---
需求编号: R260113001
任务名称: 数据源逻辑删除取消自动删除表列权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/1/13 11:55
开发跟进人: 刘兴娟
测试跟进人: 
commit-id:
  - 0dc4e5e38
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-005
---
# R260113001 - 数据源逻辑删除取消自动删除表列权限
## 任务描述
（分支类型：fix bug 修复）⚠️ 腾讯文档登记的任务描述为"前台删除顶层资源或文件夹，后台恢复删除的资源，前台不显示"，但本 commit 实际主题与描述不一致（见"实现记录"数据质量提示）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
数据源改为逻辑删除（`core_logical_deleted` 记录）后，不再需要在删除时物理清除 `sys_auth_datasource_tables` 中的授权记录。因此将原来在 `DatasourceServer.delete` 之后自动删除授权记录的切面注释停用，避免逻辑删除误删授权数据。
涉及模块：
- 后端：权限缓存切面 `TablePermissionCacheAspect`
涉及原版文件：`core/core-backend/src/main/java/io/dataease/modify/aspect/TablePermissionCacheAspect.java`
---
## 数据库设计
无数据库结构变更。逻辑删除通过 `core_logical_deleted` 表记录（既有机制）。
---
## API设计
无新增/修改对外 API。
。
---
## 前端设计
无前端变更。
---
## 后端设计
- `TablePermissionCacheAspect.java`：将监听 `DatasourceServer.delete(..)` 的 `@AfterReturning` 切面整体注释掉（含其方法体），原因是数据源已采用逻辑删除，不应再删除 `sys_auth_datasource_tables` 的授权记录。
---
## 实现记录
commit `0dc4e5e38`（"数据源逻辑删除取消自动删除表列权限"）：
- `core/core-backend/src/main/java/io/dataease/modify/aspect/TablePermissionCacheAspect.java`（CHG-005）：
  - 注释掉 `@AfterReturning(pointcut = "execution(* io.dataease.datasource.server.DatasourceServer.delete(..))")` 切面及其方法体，停止在数据源删除后自动删除授权记录。
⚠️ **数据质量提示（源码即真理）**：腾讯文档登记的任务描述"前台删除顶层资源或文件夹，后台恢复删除的资源，前台不显示"与本次 commit 实际主题"数据源逻辑删除取消自动删除表列权限"不符。源码实际改动为停用删除授权切面。CSV 描述可能对应其他 commit 或登记有误，建议向开发跟进人（刘兴娟）核实。
源码核实：当前 `TablePermissionCacheAspect` 中该 `@AfterReturning` 切面已被注释（`/* ... */` 包裹），确认停用。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260119）
- UAT（L6）：结果（测试跟进人为空，测试状态未填）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
