---
需求编号: R260122004
任务名称: 获取组件数据不写入日志表
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2026/1/22 15:53
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年2月5日
commit-id:
  - 312a83a07
updated: 2026-07-13
关联Change:
  - CHG-022
---
# R260122004 - 获取组件数据不写入日志表
## 任务描述
获取组件数据不需要写入至表中（操作日志表），能在日志文件中查看就行。避免高频的组件数据请求刷爆操作日志表。
## 背景
`ChartDataServer.getData` 上有 `@Log(title=..., description="获取组件数据", ...)` 注解，每次组件取数都会落操作日志表，量大且价值低，影响日志表性能与可读性。
## 目标
移除 `获取组件数据` 接口的 `@Log` 注解，仅保留应用日志文件输出，不再写入操作日志表。
## 设计方案
删除 `ChartDataServer.getData` 方法上的 `@Log(...)` 注解（保留 `@DeLinkPermit` 权限校验）。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口（仅去除日志切面注解，接口契约不变）。
## 前端设计
无前端逻辑变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/chart/server/ChartDataServer.java`（CHG-022）
- `getData(ChartViewDTO)` 方法：移除 `@Log(title = "#chartViewDTO.busiFlag", description = "获取组件数据", businessType = BusinessType.OTHER, operatorType = OperatorType.OTHER, includeParamNames = {"id","tableId","sceneId"})`；保留 `@DeLinkPermit("#p0.sceneId")`。
## 实现记录
> 以下基于 `git show 312a83a07`（commit message：获取组件数据不记录在日志表中，作者 lxj，2026-01-27）的真实改动：
- `ChartDataServer.java`：`getData` 上方删除 `@Log(...)` 整行注解，仅留 `@DeLinkPermit` 与 `@Override`。
## 测试与验收
- 多次触发组件取数：操作日志表不再新增"获取组件数据"记录。
- 应用日志文件仍可观察到对应取数日志。
- 回归：组件数据获取功能、权限校验正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/chart/server/ChartDataServer.java`
