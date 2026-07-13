---
需求编号: R25072101
任务名称: 日志中增加组件刷新日志，记录组件刷新失败的情况，需展示实际执行的sql
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/7/21 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
在组件刷新（图表数据刷新）时增加日志记录，重点记录刷新失败的情况，并在日志中展示实际执行的 SQL，便于问题定位。
## 背景
组件刷新失败时原有日志缺少上下文（尤其是实际执行的 SQL），排障困难。
## 目标
- 组件刷新异常时记录日志。
- 日志包含实际执行的 SQL 语句。
## 设计方案
在组件数据查询/刷新异常捕获处补充日志输出，携带 SQL 上下文。
## 数据库设计
未识别结构变更。
## API设计
数据质量待核实：未见新增接口证据，为日志增强，非独立端点。
## 前端设计
- 源码线索：`core/core-frontend/src/config/axios/refresh.ts`（前端刷新请求配置）。
- 推测前端刷新失败回调补充错误上报/埋点。
## 后端设计
- 源码线索：`core/core-backend/src/main/resources/db/migration/V2.10.1.0.20251030_ddl.sql` 含日志相关 DDL。
- 推测在 `ChartDataServer` 等组件数据查询服务（`@Log` 或异常捕获）处记录 refresh 失败日志，operParam 携带实际 SQL。
- 关联已写需求 R260122006（自定义 SQL 日志保留完整 SQL）为同类日志完善思路。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-022（ChartDataServer 组件数据）/ 日志切面相关。
## 测试与验收
- 构造组件刷新失败场景（如 SQL 语法错误），日志中可见失败记录。
- 日志含实际执行的 SQL，便于复现。
## Review记录
## 参考资料
- 源码线索：`core/core-frontend/src/config/axios/refresh.ts`、`core/core-backend/src/main/resources/db/migration/V2.10.1.0.20251030_ddl.sql`
