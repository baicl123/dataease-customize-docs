---
需求编号: R25100905
任务名称: 批量列权限配置样式调整
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/9
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
## 任务描述
批量列权限配置的样式需要调整：表名和列名的输入框/选择框上下挤到一起了，需要拉开间距、对齐，保证可读性。
## 背景
在数据源批量授权对话框中，"列权限配置"区域以弹窗（`authColumns` 组件）形式配置表名与列名。早期版本该弹窗内部布局紧凑、表名与列名控件间距不足，视觉上挤压在一起，易误操作且不易辨认。
## 目标
优化批量列权限配置弹窗的内部布局，使表名、列名及相关控件留出合理间距与对齐方式。
## 设计方案
- 批量列权限配置使用独立对话框承载 `authColumns` 组件（宽度 1000px、高度 690px）。
- 在 `authDrShare.vue` 的"列权限配置"表单项与"批量列权限配置"对话框之间统一间距与排版。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/authDrShare.vue`
- 列权限配置表单项（约 200-215 行）：`v-if="isDatasource"` 控制显示；`columnPermissionType` 单选（不设置 / 自定义），自定义时展示"配置列权限"按钮与提示文案。
- 批量列权限配置对话框（约 227-243 行）：`batchColumnDialogVisible` 控制，标题"批量列权限配置"，宽度 `width="1000px"`、高度 `style="height: 690px;"`，内部挂载 `<authColumns :user-data="batchColumnUserData" @confirm="handleBatchColumnConfirm" />`。
- 列权限规则提示（约 262-271 行）：数据源下显示 tooltip"表列权限在外部设置"。
## 后端设计
无后端逻辑变更。
## 实现记录
> 数据质量待核实：本需求在 CSV 中无 commit id，无法 `git show` 核对；以下基于当前 `authDrShare.vue` 源码现状与需求描述推断。
- 弹窗尺寸与 `authColumns` 组件布局为当前源码可见结构，样式调整应在该对话框/组件内部完成。
## 测试与验收
- 打开数据源批量授权 → 列权限配置 → 配置列权限，确认表名/列名控件间距正常、不再挤压。
- 回归：单条数据源授权列权限配置不受影响。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/components/modify/authDrShare.vue`
