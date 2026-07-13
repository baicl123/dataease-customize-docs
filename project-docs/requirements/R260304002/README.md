---
需求编号: R260304002
任务名称: 导出中心标签页数量显示修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/4 14:40
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - 5bf2cc240
updated: 2026-07-13
关联Change:
  - CHG-FE-005
---
# R260304002 - 导出中心标签页数量显示修复
## 任务描述
L2 数据导出中心，成功的有数量，但是当滚动条停在"导出中"标签时，成功数量显示为 0。
## 背景
导出中心切换标签时用 `exportTasks(activeName.value)` 仅查询当前标签数据来刷新所有标签计数；停在"导出中"时只拉了该标签数据，导致"全部/成功"等标签计数为 0（实际有数据）。
## 目标
切换标签刷新时统一查询"全部"数据来重新计算各标签计数，避免计数显示异常。
## 设计方案
`ExportExcel.vue` 的 `handleClick` 与 `init` 定时刷新中，将 `exportTasks(activeName.value)` 改为 `exportTasks('ALL')`，统一以全量数据计算各标签数量。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口（复用 `exportTasks` 并传 `'ALL'`）。
## 前端设计
文件：`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`（CHG-FE-005）
- `handleClick(tab)`：`exportTasks(activeName.value)` → `exportTasks('ALL')`，随后按 `tabList` 重新计算各标签 `label` 数量。
- `init(params)`：定时刷新（`activeName === 'IN_PROGRESS'`）同样改为 `exportTasks('ALL')`。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show 5bf2cc240`（commit message：修复数据导出中心标签页显示数量问题，作者 lxj，2026-03-06）的真实改动：
- `ExportExcel.vue` 两处 `exportTasks(activeName.value)` 均改为 `exportTasks('ALL')`，保证各标签计数基于全量任务数据。
## 测试与验收
- 导出中心停在"导出中"标签：成功/全部等标签数量正确显示（非 0）。
- 各标签切换：数量实时准确。
- 回归：导出任务的创建、下载、状态流转正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`
