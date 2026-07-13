---
需求编号: R25102212
任务名称: 列权限操作日志类型应为授权
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/22
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-010
---
## 任务描述
对列权限进行操作时，操作日志的业务类型/描述应为"授权"相关，而非其它类型。
## 背景
列权限的增删改操作通过 `@Log` 注解落到操作日志。早期列权限操作未正确标记为授权类（`BusinessType.GRANT`），日志归类不准确。
## 目标
将列权限相关操作日志的业务类型统一修正为"授权（`GRANT`）"。
## 设计方案
在数据源权限 Controller 的列权限操作 `@Log` 注解上，将 `businessType` 设为 `BusinessType.GRANT`，并修正 `description`。
## 数据库设计
无数据库结构变更（写入既有 `sys_operation_log`）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`
- 新增数据源权限（约 108 行）：`@Log(title = "数据源", description = "新增数据源权限", businessType = BusinessType.GRANT)`
- 更新数据源权限（约 136 行）：`@Log(title = "数据源", description = "更新数据源权限", businessType = BusinessType.GRANT)`
- 删除数据源权限（约 48 行）：`@Log(title = "数据源", description = "删除数据源权限", businessType = BusinessType.GRANT)`
列权限作为数据源权限的子类，其日志随上述授权类注解归类。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `SysAuthDrShareController.java` 源码现状推断。
- 当前三处权限操作 `@Log` 的 `businessType` 均为 `GRANT`，列权限操作的日志类型已归类为"授权"。
## 测试与验收
- 配置/修改/删除列权限后，操作日志的业务类型为"授权"。
## Review记录:
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`
