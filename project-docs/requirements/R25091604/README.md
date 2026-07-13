---
需求编号: R25091604
任务名称: 权限设置弹窗竖拉动态调整
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/16 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
# R25091604 - 权限设置弹窗竖拉动态调整
## 任务描述
竖着拉（纵向拖拽调整高度）权限设置框的时候也需要动态调整（弹窗高度/内容随拖拽实时适配）。
## 背景
授权弹窗（`shareComponent.vue`）高度调整时内部内容/滚动区域未同步重算，导致纵向拖拽体验不佳。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于 `shareComponent.vue` 现状推断。
## 设计方案
`shareComponent.vue` 的弹窗/dialog 支持纵向拖拽调整高度（`resizable`/`height` 绑定），且内部表格/滚动区域随高度变化动态重算布局。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）
- 授权弹窗/dialog 高度可纵向拖拽调整；`@resize` 或 `height` 变化时重算权限列表表格高度与滚动区。
## 后端设计
无后端逻辑变更。
## 实现记录
> 无 commit 可核对，以下基于 `shareComponent.vue` 现状推断（待核实）：
- 授权弹窗支持高度拖拽并动态调整内部布局（与 R25102414 同组件，含 `adminCount` 等增强）。
## 测试与验收
- 纵向拖拽授权弹窗：高度变化平滑，内部列表/滚动区实时适配。
- 回归：授权列表、权限编辑交互正常（见 R25102414）。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`
