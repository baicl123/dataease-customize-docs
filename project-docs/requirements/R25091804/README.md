---
需求编号: R25091804
任务名称: 授权弹窗标题显示"权限管理-资源名称"
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/18 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
# R25091804 - 授权弹窗标题显示"权限管理-资源名称"
## 任务描述
弹窗的标题没有显示，弹窗标题可以改为"权限管理 - 资源名称"，与"添加权限"区分开。
## 背景
授权弹窗（`shareComponent.vue`）标题未体现资源名称，与"添加权限"入口混淆；需在标题中展示"权限管理 - {资源名称}"。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于 `shareComponent.vue` 现状推断。
## 设计方案
`shareComponent.vue` 弹窗 `title` 改为 `权限管理 - ${resourceName}`（由传入的 `resourceName`/`node.name` 拼接），与"添加权限"对话框区分。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）
- 弹窗 `:title="`权限管理 - ${resourceName}`"` 或等价拼接；"添加权限"子对话框保持独立标题。
## 后端设计
无后端逻辑变更。
## 实现记录
> 无 commit 可核对，以下基于 `shareComponent.vue` 现状推断（待核实）：
- 授权弹窗标题按资源名称动态拼接（与 R25102414/R25091604 同组件）。
## 测试与验收
- 打开某资源授权弹窗：标题显示"权限管理 - {资源名称}"。
- "添加权限"子对话框标题独立，不混淆。
- 回归：授权编辑交互正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`
