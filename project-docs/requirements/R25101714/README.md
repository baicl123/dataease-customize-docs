---
需求编号: R25101714
任务名称: 授权删除操作日志类型应为"授权"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/17 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-009
---
# R25101714 - 授权删除操作日志类型应为"授权"
## 任务描述
授权的删除操作，操作类型应该是"授权"，而不是"删除"（操作日志中需正确归类）。
## 背景
授权相关操作（含删除授权）的操作日志 `businessType`/`operatorType` 被记为"删除"，导致审计时无法区分"删除资源"与"删除授权"。需将授权类操作统一归为"授权"类型。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于 `SysAuthShareService` 日志注解推断。
## 设计方案
`SysAuthShareService`（及 `SysAuthDrShareServiceImpl`）的删除授权方法 `@Log` 注解的 `businessType`/`operatorType` 改为"授权"类型（与 R25102204/R25102209 同源修复）。
## 数据库设计
无数据库结构变更（仅操作日志类型枚举值调整）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更（日志类型由后端 `@Log` 决定）。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`（CHG-009）
- 删除授权方法 `@Log(... businessType = 授权, operatorType = 授权 ...)`（具体枚举以项目 `BusinessType` 为准）。
## 实现记录
> 无 commit 可核对，以下基于 `SysAuthShareService` 日志注解推断（待核实）：
- 删除授权操作的 `@Log` 操作类型由"删除"改为"授权"（与 R25102204/R25102209 同源）。
## 测试与验收
- 删除某资源授权：操作日志操作类型显示为"授权"。
- 审计：授权类操作可正确归类。
- 回归：资源删除日志仍为"删除"。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R25102204、R25102209
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`
