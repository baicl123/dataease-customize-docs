---
需求编号: R25101506
任务名称: 获取组件数据时 title 为 null
任务状态: 已投产
系统: BI
功能模块: 仪表板,数据大屏
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-011
  - CHG-009
---
# 获取组件数据时 title 为 null
## 任务描述
获取组件数据时，返回的 `title` 为 `null`（应为组件/图表名称）。
## 背景
仪表板/数据大屏预览或导出取数时，组件元数据（含 `title`）未正确回填，导致依赖 `title` 的展示/日志/导出文件名出现异常（空标题）。
## 目标
获取组件数据时正确返回 `title`（组件/图表名称非空）。
## 设计方案
在组件数据查询/组装逻辑中补齐 `title` 字段来源（从组件配置或视图元信息取名称），避免 `null`。
## 数据库设计
无。
## API设计
无新增或变更接口（字段补齐）。
## 前端设计
- 组件数据获取/渲染处（`DashboardPreviewShow.vue` 等，CHG-FE-011）在拿到数据后校验并回填 `title`。
## 后端设计
- 组件数据接口（`VisualizationStoreServer`/取数服务）在组装返回对象时设置 `title`（CHG-009 数据服务）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与组件数据 `title` 组装逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：预览取数前端 → CHG-FE-011；后端取数 → CHG-009。
## 测试与验收
- 打开仪表板/数据大屏，确认组件数据 `title` 非空，导出/日志中标题正确。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）
