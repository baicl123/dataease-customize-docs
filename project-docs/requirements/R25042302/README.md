---
需求编号: R25042302
任务名称: 数据大屏导出 Excel/原始明细失败无提示且日志误判正常
任务状态: 已投产
系统: BI
功能模块: 数据大屏
任务分类: bug
优先级: 5
登记人: 唐柏蔚
登记日期: 2025/4/23 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-011
  - CHG-009
---
# 数据大屏导出 Excel/原始明细失败无提示且日志误判正常
## 任务描述
选择数据大屏，进入详情点击"导出 Excel"或"导出原始明细"时导出失败，且无任何提示信息；同时后台该操作日志状态却显示为"正常"。
## 背景
数据大屏的导出链路（预览组件 `DashboardPreviewShow.vue` / `UserViewEnlarge.vue`，CHG-FE-011）在异常时未向上抛出/提示，且操作日志在请求入口即记"成功"，未等异步导出结果，导致"失败无提示 + 日志状态正常"的失真。
## 目标
数据大屏导出失败时给出明确错误提示；操作日志状态以实际导出结果（成功/失败）为准。
## 设计方案
- 前端导出调用捕获异常并 `ElMessage.error` 提示（而非静默）。
- 后端数据大屏导出接口/异步导出任务在处理失败时回写日志状态为失败（`ExportCenter` 任务状态机）；成功才记"正常"。
## 数据库设计
无（依赖导出任务状态表）。
## API设计
无新增或变更接口（增强错误提示与日志状态回填）。
## 前端设计
- `core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）与 `UserViewEnlarge.vue`：导出按钮点击增加异常捕获与失败提示。
## 后端设计
- 数据大屏导出服务（`VisualizationStoreServer`/导出任务）在异常分支回写失败状态，避免日志误判（CHG-009 日志/导出体系）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与数据大屏导出/日志体系核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：预览/导出前端 → CHG-FE-011；后端导出日志 → CHG-009。
## 测试与验收
- 构造一次数据大屏导出失败（如底层数据集异常）；前端弹出失败提示，且操作日志状态为"失败"而非"正常"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）
- 源码：`core/core-frontend/src/components/visualization/UserViewEnlarge.vue`
