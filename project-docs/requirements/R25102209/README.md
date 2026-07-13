---
需求编号: R25102209
任务名称: 数据集/仪表板/大屏权限操作日志类型统一为"授权"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/22 0:00
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-018
  - CHG-021
  - CHG-022
---
# R25102209 - 数据集/仪表板/大屏权限操作日志类型统一为"授权"
## 任务描述
数据集、仪表板、数据大屏的权限相关操作，操作类型都改为"授权"（与 R25101714/R25102204 同源修复，覆盖三类资源的授权入口）。
## 背景
各类资源的授权操作日志类型未统一为"授权(4)"，审计时需按资源类型分别归类。需对数据集/仪表板/数据大屏的授权操作统一归为"授权"类型。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于各资源授权 Server 的 `@Log` 注解推断。
## 设计方案
对数据集（`DatasetTreeServer`/`SysAuthDrShareServiceImpl`）、仪表板/数据大屏（`DataVisualizationServer`/`SysAuthShareService`）的授权增删改操作，`@Log` 的 `operatorType` 统一为"授权(4)"。
## 数据库设计
无数据库结构变更（操作日志类型枚举调整）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更（操作类型由后端 `@Log` 写入）。
## 后端设计
文件：`SysAuthShareService.java`（CHG-009）、`SysAuthDrShareServiceImpl.java`、`DatasetTreeServer.java`（CHG-018）、`DataVisualizationServer.java`（CHG-022）
- 三类资源授权操作的 `@Log` `operatorType` 改为"授权(4)"。
## 实现记录
> 无 commit 可核对，以下基于各资源授权 Server `@Log` 注解推断（待核实）：
- 数据集/仪表板/数据大屏授权操作 `operatorType` 统一为"授权(4)"（与 R25101714/R25102204 同源）。
## 测试与验收
- 对三类资源进行授权/取消授权：操作日志类型均显示"授权(4)"。
- 审计：授权类操作可跨资源类型正确归类。
- 回归：其他操作日志类型正确。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R25101714、R25102204
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthShareService.java`
