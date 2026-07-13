---
需求编号: R260121002
任务名称: 工作台最近使用/收藏可正常分享仪表板/数据大屏
任务状态: 已投产
系统: BI
功能模块: 工作台
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/1/21 17:57
开发跟进人: 刘兴娟
commit-id:
  - bfb4c9e1f
投产日期: 
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-SHARE-PANEL
---
# 工作台最近使用/收藏可正常分享仪表板/数据大屏
## 任务描述
对仪表板有管理权限，但在工作台"最近使用"/"最近收藏"页面无法通过分享按钮分享；且最近使用列表显示也有问题（不显示）。
## 背景
工作台 `ShortcutTable.vue` 的分享组件（share）接收的 `resource-type` 直接用了列表行的 `type` 字段值（`panel`/`screen`），而分享/授权组件内部按 `dashboard`/`dataV` 判定。类型值不匹配导致分享入口失效（且影响最近使用列表渲染）。需统一为 `panel→dashboard`、`screen→dataV`。
## 目标
在工作台"最近使用"/"最近收藏"中，对具备管理权限的仪表板/数据大屏，分享按钮可正常分享；列表正确显示。
## 设计方案
`ShortcutTable.vue` 分享组件 `:resource-type` 由 `scope.row.type` 映射为 `scope.row.type === 'panel' ? 'dashboard' : (scope.row.type === 'screen' ? 'dataV' : scope.row.type)`，使分享/授权组件按正确类型判定（CHG-FE-004 + CHG-SHARE-PANEL）。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/workbranch/ShortcutTable.vue`（约 457–463 行，commit `bfb4c9e1f`）：分享组件 `resource-type` 做 `panel→dashboard`/`screen→dataV` 映射（CHG-FE-004）。
## 后端设计
- 分享/授权以正确类型（`dashboard`/`dataV`）走 `SysAuthShareService` 判定（CHG-SHARE-PANEL / CHG-009）。
## 实现记录
- commit `bfb4c9e1f`（修复仪表板数据大屏有管理权限但是在工作台最近使用最近收藏页面不能分享）：`ShortcutTable.vue` +1/-1（resource-type 映射）。
## 测试与验收
- 对具备管理权限的仪表板/数据大屏，在工作台最近使用/收藏页点击分享按钮可正常拉起分享；列表正常显示。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/workbranch/ShortcutTable.vue`（CHG-FE-004）
