---
需求编号: R25091702
任务名称: 导出中心文件7天有效期并提示到期
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/17 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-028
---
# R25091702 - 导出中心文件7天有效期并提示到期
## 任务描述
下载/导出中心的文件设置 7 天有效期，且在页面上显示"x 天后到期"。
## 背景
导出文件长期留存占用存储且存在安全风险；需设置有效期并在前端展示剩余天数。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于导出中心服务推断。
## 设计方案
导出完成记录写入过期时间（创建时间 + 7 天）；导出中心列表展示"x 天后到期"，过期文件不可下载/自动清理。
## 数据库设计
导出记录表增加过期时间字段（如 `expire_time`），由导出完成时计算（7 天）。
## API设计
无新增或变更的 HTTP 接口（导出记录含过期字段）。
## 前端设计
文件：`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`（CHG-FE-005）
- 列表项展示剩余天数 `x 天后到期`；过期项禁用下载并标注已过期。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/visualization/server/DataVisualizationServer.java`（导出中心，CHG-022）/ `ExportCenterServer`
- 导出完成时写入 `expire_time = create_time + 7天`；查询时返回剩余天数；定时清理过期文件。
## 实现记录
> 无 commit 可核对，以下基于导出中心服务推断（待核实）：
- 导出记录含 7 天有效期与剩余天数展示逻辑（与 R260117001/R25091701 同导出中心组件）。
## 测试与验收
- 导出文件：列表显示"x 天后到期"。
- 超过 7 天：文件不可下载/自动清理。
- 回归：导出创建/下载正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/visualization/server/DataVisualizationServer.java`
