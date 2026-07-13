---
需求编号: R25102105
任务名称: 授权用户的导出权限导出无响应
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 刘兴娟
登记日期: 2025/10/21 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 授权用户的导出权限导出无响应
## 任务描述
对授权用户授予"导出"权限后，该用户执行导出没有反应（无响应）。
## 背景
仪表板/数据大屏导出需同时具备：① 功能权限（导出按钮可见）；② 资源授权中的"导出"权限（authType 对应位）。若导出入口未正确读取授权中的导出位，或导出请求因权限校验失败被静默拦截，授权用户点击导出会"无反应"。
## 目标
拥有导出授权的用户点击导出可正常触发导出（而非无响应）。
## 设计方案
导出入口与导出请求统一以 `SysAuthShareService` 授权判定（含顶层 `getTopLevelResourceId` 回溯）校验"导出"权限位；前端导出按钮据授权可见并可点击，后端导出接口返回明确错误（而非静默失败）。
## 数据库设计
无（依赖 `sys_auth_share` 导出权限位）。
## API设计
无新增或变更接口（修正导出权限校验）。
## 前端设计
- 仪表板导出入口（工具栏 `DbToolbar.vue`，CHG-FE-004；预览 `DashboardPreviewShow.vue`，CHG-FE-011）据授权中"导出"位展示并响应点击。
- `DeResourceTree.vue` 的导出相关入口以授权判定可见/可点。
## 后端设计
- 导出接口以 `SysAuthShareService` 校验 `dashboard`/`dataV` 的导出授权（含顶层回溯，CHG-009）；权限不足返回明确提示而非静默无响应。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与导出权限校验（授权位 + 顶层判定）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：导出入口 → CHG-FE-004 / CHG-FE-011 / CHG-SHARE-PANEL；后端导出授权 → CHG-009。
## 测试与验收
- 对普通用户授予某仪表板"查看 + 导出"；该用户进入仪表板点击导出，正常触发导出下载。
- 仅"查看"无导出授权的用户点击导出，给出明确无权限提示（不静默无响应）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/components/dashboard/DbToolbar.vue`（CHG-FE-004）
- 源码：`core/core-frontend/src/views/dashboard/DashboardPreviewShow.vue`（CHG-FE-011）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（授权判定）
