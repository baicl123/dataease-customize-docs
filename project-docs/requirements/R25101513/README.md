---
需求编号: R25101513
任务名称: 更改权限操作日志描述修正
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 董婉晴
登记日期: 2025/10/15
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-010
---
## 任务描述
更改权限的时候，操作日志显示"更新数据源编辑权限"，日志描述不准确，应修正为与实际操作一致的文案。
## 背景
数据源权限的增删改操作通过 `@Log` 注解记录操作日志。早期"更新数据源权限"的日志 `description` 写为"更新数据源编辑权限"，表述与实际授权动作不符。
## 目标
修正权限变更操作的日志描述文案，使其与真实操作（新增/更新/删除数据源权限）一致。
## 设计方案
调整 `SysAuthDrShareController` 上 `@Log` 注解的 `description` 字段，使日志文案准确。
## 数据库设计
无数据库结构变更（操作日志写入既有 `sys_operation_log` 表，仅文案变化）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`
- 删除数据源权限（约 48 行）：`@Log(title = "数据源", description = "删除数据源权限", businessType = BusinessType.GRANT)`
- 新增数据源权限（约 108 行）：`@Log(title = "数据源", description = "新增数据源权限", businessType = BusinessType.GRANT)`
- 更新数据源权限（约 136 行）：`@Log(title = "数据源", description = "更新数据源权限", businessType = BusinessType.GRANT)`
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `SysAuthDrShareController.java` 源码现状推断。
- 当前三处 `@Log` 的 `description` 已分别为"删除/新增/更新数据源权限"，"更新数据源编辑权限"的不准确文案已被修正。
## 测试与验收
- 新增 / 更新 / 删除数据源权限后，在操作日志中核对描述分别为"新增/更新/删除数据源权限"。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`
