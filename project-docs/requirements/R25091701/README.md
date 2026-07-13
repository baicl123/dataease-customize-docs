---
需求编号: R25091701
任务名称: 导出中心页面自动刷新下载进度
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/9/17 0:00
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-FE-005
---
# R25091701 - 导出中心页面自动刷新下载进度
## 任务描述
下载/导出中心页面不会自动刷新，看不到下载进度。
## 背景
导出中心（`ExportExcel.vue`）依赖定时轮询 `exportTasks` 刷新任务状态；若轮询未启用或条件不满足，用户看不到实时进度。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于 `ExportExcel.vue` 现状推断。
## 设计方案
导出中心 `ExportExcel.vue` 通过 `setInterval` 定时调用 `exportTasks` 刷新任务列表与进度；确保轮询在打开抽屉时启动、关闭时清理，使下载进度可见。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口（复用 `exportTasks`）。
## 前端设计
文件：`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`（CHG-FE-005）
- `init(params)`：启动 `setInterval` 定时 `exportTasks(...)` 刷新；`activeName === 'IN_PROGRESS'` 时刷新（参见 R260304002 修复计数逻辑）。
- 抽屉关闭时 `clearInterval` 停止轮询。
## 后端设计
无后端逻辑变更。
## 实现记录
> 无 commit 可核对，以下基于 `ExportExcel.vue` 现状推断（待核实）：
- 导出中心通过定时轮询 `exportTasks` 展示任务进度；与 R260304002 同源组件。
## 测试与验收
- 导出任务进行中：导出中心页面实时显示进度（无需手动刷新）。
- 抽屉关闭：轮询停止。
- 回归：导出创建/下载/状态流转正常（见 R260304002）。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`
