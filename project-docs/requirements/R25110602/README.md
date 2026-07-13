---
需求编号: R25110602
任务名称: 无导出权限时组件导出按钮须提示无权限
任务状态: 已投产
系统: BI
功能模块: 仪表板,数据大屏
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/11/6 11:46
开发跟进人: 
commit-id: []
投产日期: 2026年1月22日
updated: 2026-07-13
关联Change:
  - CHG-FE-011
  - CHG-FE-004
  - CHG-009
---
# 无导出权限时组件导出按钮须提示无权限
## 任务描述
当用户没有仪表板/数据大屏的导出权限时，点击组件上的"导出"与"导出 Excel"两个按钮，都应提示"没有权限"（而非无反应或静默）。
## 背景
与 R25102105 同类：导出按钮在权限不足时需给出明确提示，避免"点了没反应"的困惑。备注说明部分大屏因直接导入模板、无对应真实数据集而无法下载，属正常，但仍应在无导出权限时提示无权限。
## 目标
无导出权限的用户点击组件"导出"/"导出 Excel"按钮，弹出"没有权限"提示。
## 设计方案
组件导出按钮（`DashboardPreviewShow.vue` 导出区域，CHG-FE-011；工具栏 `DbToolbar.vue`，CHG-FE-004）点击时先校验导出授权（含顶层 `getTopLevelResourceId` 回溯），无权限则 `ElMessage.error('没有权限')` 并阻断；后端导出接口同样返回明确无权限错误。
## 数据库设计
无（依赖 `sys_auth_share` 导出权限位）。
## API设计
无新增或变更接口（修正导出权限校验与提示）。
## 前端设计
- `core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）：组件导出/导出 Excel 按钮点击前校验导出授权，无权限提示。
- `core/core-frontend/src/components/dashboard/DbToolbar.vue`（CHG-FE-004）：工具栏导出按钮同步校验与提示。
## 后端设计
- 导出接口以 `SysAuthShareService` 校验 `dashboard`/`dataV` 导出授权（含顶层回溯，CHG-009）；权限不足返回明确提示而非静默无响应。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与导出权限校验/提示逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：预览导出 → CHG-FE-011；工具栏 → CHG-FE-004；后端导出授权 → CHG-009。
## 测试与验收
- 仅"查看"无导出授权的用户，在组件上点击"导出"/"导出 Excel"，均弹出"没有权限"提示。
- 有导出授权用户点击，正常触发导出。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）
- 源码：`core/core-frontend/src/components/dashboard/DbToolbar.vue`（CHG-FE-004）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（授权判定）
