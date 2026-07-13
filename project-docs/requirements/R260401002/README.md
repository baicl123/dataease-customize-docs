---
需求编号: R260401002
任务名称: 数据源列权限明细排除角色类型显示异常修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 刘兴娟
登记日期: 2026-04-01
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - d3cf56d5
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-010
---
# R260401002 - 数据源列权限明细排除角色类型显示异常修复
## 任务描述
来自腾讯文档的任务描述（原文）：
> 后台给该数据源授权了超级管理员角色，前台显示有问题
补充理解：在数据源权限管理页面，“列权限”标签页按字段列出已配置的列权限明细时，若出现“超级管理员”这类**角色（role）**类型的授权对象，前端展示会出现异常（角色类型不应作为按字段列出的列权限明细行出现，但其记录被错误地纳入结果集）。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：fix：bug修复
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
数据源列权限明细通过 `SysAuthDrShareMapper.xml` 中按 `column_ids` 关联查询 `sys_auth_dr_share_column` 与 `sys_auth_dr_share`（`auth_obj_type` 区分 user/dept/post/role）。当某数据源对“超级管理员”角色授予了包含列权限的授权时，查询未排除 `auth_obj_type='role'` 的记录，导致角色类型的聚合结果混入“按字段列出”的明细视图，造成前台渲染异常。
---
## 目标
- 在列权限明细的两处查询中排除 `auth_obj_type='role'`，使角色类型不再作为字段级列权限明细展示；
- 不改动表权限/基础权限的既有逻辑，仅修正列权限查询的过滤条件。
---
## 设计方案
- 后端 MyBatis Mapper 中的两处列权限查询（按 `column_ids` 关联 `sac.id`）各增加条件 `and sadt.auth_obj_type != 'role'`；
- 前端无改动，角色类型的列权限仍通过角色本身继承，无需在字段明细中逐字段列出。
- 涉及原版文件：`core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`（既有文件，侵入权限 Mapper）
---
## 数据库设计
无数据库结构变更。仅调整查询 SQL 的 WHERE 条件，未新增表/字段/索引。
---
## API设计
无新增或变更的对外接口。本修复仅调整 Mapper 内部查询条件，Controller / Service 接口签名与路径不变。
---
## 前端设计
无前端改动。前台列权限标签页的渲染逻辑未变，数据源查询结果集已不包含 role 类型记录后，展示自然恢复正常。
---
## 后端设计
- `SysAuthDrShareMapper.xml` 两处列权限查询（约第 95 行、第 145 行附近的 `<where>` 内）各追加：
  ```sql
  and sadt.auth_obj_type != 'role'
  ```
- 仅影响列权限（`column_ids IS NOT NULL`）的明细查询，表权限与基础权限查询不受影响。
---
## 实现记录
commit `d3cf56d5`（修复数据源显示列权限问题，作者 czl，+2 行）：
- `core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`
  - 两处按字段列出列权限的查询增加 `and sadt.auth_obj_type != 'role'` 条件，分别位于 `sadt.datasource_id = #{query.dataResourceId}` 之后。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260401
- UAT（L6）：已完成（CSV L6验证状态=已完成）
- 验收要点：对数据源授予“超级管理员”角色并配置列权限后，列权限明细标签页不再错误展示角色类型行；用户/部门/岗位类型的列权限明细正常。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-010（SysAuthDrShare 后端 Mapper）
---
