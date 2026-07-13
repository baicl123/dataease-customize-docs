---
需求编号: R260106001
任务名称: 授权岗位/部门列权限多记录修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 刘兴娟
登记日期: 2026/1/6 9:00
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2026年1月22日
commit-id:
  - f1ad30e0
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-010
---
# R260106001 - 授权岗位/部门列权限多记录修复
## 任务描述
授权按钮给岗位/部门授权，给已授权岗位或部门配置列权限时，如果同时勾选多张表配置列权限，会出现多条已授权记录（应参考给用户授权的单记录行为）。
## 背景
`SysAuthDrShareMapper.xml` 的 `resultMap` 以 `user_id` 作为 `<id>`，当按岗位/部门授权且跨多表配置列权限时，MyBatis 一级缓存/映射以 `user_id` 去重失效，导致生成多条重复授权记录。需将 `<id>` 改为 `sys_auth_datasource_tables` 的 `id` 主键。
## 目标
修复按岗位/部门授权配置列权限时产生多条重复记录的问题，使行为对齐"按用户授权"的单记录结果。
## 设计方案
- `SysAuthDrShareMapper.xml` 的 `resultMap`：`<id>` 由 `user_id` 改为 `id`（表的 `id` 列），并将原误放的 `<result property="id">` 移除，新增 `<result property="userId">`。
- `CalciteProvider`：`getConnectionFromPool` 子 Schema 判断增加 `!alias.equals("s_a_985188400292302848")` 排除特定内置 Schema。
- `application.yml`：调整 MyBatis SQL 日志级别（`io.dataease: DEBUG`，注释掉 stdout 实现）。
## 数据库设计
无数据库结构变更（仅 resultMap 映射调整）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
- `core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`（CHG-010）：`resultMap` 的 `<id property="id" column="id"/>`，原 `<id property="userId">` 改为 `<result>`；移除重复的 `<result property="id">`。
- `core/core-backend/src/main/java/io/dataease/datasource/provider/CalciteProvider.java`（CHG-020）：`getConnectionFromPool` 子 Schema 缺失判断追加 `&& !alias.equals("s_a_985188400292302848")`。
- `core/core-backend/src/main/resources/application.yml`：日志级别 `io.dataease: DEBUG`，注释 MyBatis stdout log-impl。
## 实现记录
> 以下基于 `git show f1ad30e0`（commit message：resultMap 改以 id 为主键，作者 czl，2026-01-06）的真实改动：
- `SysAuthDrShareMapper.xml`：`<id property="id" column="id"/>` + `<result property="userId" column="user_id"/>`，删除末尾冗余 `<result property="id">`。
- `CalciteProvider.java`：子 Schema 判断排除内置 `s_a_985188400292302848`。
- `application.yml`：SQL 日志级别调整。
## 测试与验收
- 给已授权岗位/部门同时勾选多张表配置列权限：仅生成单条授权记录（与按用户授权一致）。
- 回归：按用户授权列权限、其他数据源连接获取正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`
