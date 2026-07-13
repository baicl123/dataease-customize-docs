---
需求编号: R260122006
任务名称: 自定义 SQL 查询日志显示完整（加密）SQL
任务状态: 已投产
系统: BI
功能模块: DataEase,若依
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2026/1/22 15:57
开发跟进人: 陈泽林
commit-id:
  - e540ea08
投产日期: 2026年2月5日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 自定义 SQL 查询日志显示完整（加密）SQL
## 任务描述
自定义 SQL 查询的请求参数中存放的是加密后的 SQL，但记录不全（被截断），需要能显示完整的 SQL，不全的没有实际意义。
## 背景
操作日志 `LogAspect` 对 `oper_param` 统一 `StringUtils.substring(params, 0, length)` 截断，导致 `previewSql` 的（加密）SQL 被截断，审计时看不到完整语句。需对 `previewSql` 放行完整参数。
## 目标
`DatasetDataServer.previewSql` 的操作日志 `oper_param` 记录完整（加密）SQL，不被长度限制截断。
## 设计方案
`LogAspect.java` 在设置 `operParam` 时，对方法 `io.dataease.dataset.server.DatasetDataServer.previewSql()` 特判：直接 `setOperParam(params)`（完整），其余仍 `substring` 截断。
## 数据库设计
无（依赖操作日志表 `oper_param` 字段长度足够存完整 SQL）。
## API设计
无新增或变更接口。
## 前端设计
- 无前端改动（日志展示读取后端完整 `oper_param`）。
## 后端设计
- `core/core-backend/.../modify/aspect/LogAspect.java`（commit `e540ea08`，约 285–292 行）：`previewSql` 方法放行完整 `operParam`，其余保持截断（CHG-009 日志体系）。
## 实现记录
- commit `e540ea08`（解除previewSql的请求参数长度限制）：`LogAspect.java` +6/-1（previewSql 特判记录完整参数）。
## 测试与验收
- 执行自定义 SQL 查询（previewSql），操作日志 `oper_param` 显示完整（加密）SQL，未被截断。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../modify/aspect/LogAspect.java`（CHG-009）
