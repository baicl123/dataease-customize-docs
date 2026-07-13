---
需求编号: R25042802
任务名称: 仪表板/数据大屏权限取消后仍可通过工作台分享打开
任务状态: 已投产
系统: BI
功能模块: 工作台
任务分类: bug
优先级: 5
登记人: 唐柏蔚
登记日期: 2025/4/28 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-SHARE-PANEL
  - CHG-009
---
# 仪表板/数据大屏权限取消后仍可通过工作台分享打开
## 任务描述
某账号的仪表板/数据大屏权限已被取消，但可通过"工作台-分享"后，在"最近分享"中打开其仪表板及数据大屏（越权）。
## 背景
与 R25042801 同类：工作台"最近分享"列表原仅按分享历史展示，打开时未重新校验当前授权。权限撤销后仍可从"最近分享"打开，造成越权。
## 目标
工作台"最近分享"打开仪表板/数据大屏时，依据当前用户授权判定；已撤销权限的资源不可打开。
## 设计方案
工作台最近分享列表（`ShortcutTable.vue`，CHG-FE-004）与分享打开逻辑在打开时以 `SysAuthShareService` 当前授权判定（dashboard/dataV 可见）；越权项不予打开，或分享入口按授权置灰。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/workbranch/ShortcutTable.vue`（CHG-FE-004）：最近分享的打开入口在跳转前校验仪表板/数据大屏授权；分享组件（`share`，CHG-SHARE-PANEL）按授权控制可分享性。
## 后端设计
- `SysAuthShareService` 提供仪表板/数据大屏实时授权判定（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `ShortcutTable`/工作台分享授权校验逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：工作台前端 → CHG-FE-004；分享 → CHG-SHARE-PANEL；后端授权 → CHG-009。
## 测试与验收
- 撤销某用户某仪表板/数据大屏权限；该用户工作台"最近分享"中无法再打开该资源。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/workbranch/ShortcutTable.vue`（CHG-FE-004）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`
