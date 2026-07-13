---
需求编号: R260204004
任务名称: 列权限配置一键打开表权限配置
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/2/4 16:50
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - 808616a1
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R260204004 - 列权限配置一键打开表权限配置
## 任务描述
配置列权限的时候支持打开表权限配置弹窗。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在「列权限配置」界面直接提供入口打开「表权限（表规则）配置」弹窗，减少用户在列权限与表权限两个弹窗间反复切换的成本。
实现：将列权限组件（`authColumns.vue`）中原先的内联「修改规则」展开逻辑，改为向父组件抛出 `openTableRuleDialog` 事件；父组件（`authDrShare.vue`，即表权限/数据源权限弹窗）监听该事件后，关闭列权限对话框、打开表规则配置对话框；并在取消/保存后回退到列权限对话框，保证操作链路连贯。
涉及原版文件（侵入前端核心组件）：
- `core/core-frontend/src/components/modify/authColumns.vue`
- `core/core-frontend/src/components/modify/authDrShare.vue`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，纯前端交互联动。详见 [api.md](api.md)。
---
## 前端设计
- `authColumns.vue`：
  - `defineEmits` 增加 `'openTableRuleDialog'`。
  - 原 `toggleRuleEdit`（展开内联规则编辑）改为 `emit('openTableRuleDialog', props.userData)`，即把「修改规则」按钮行为改为触发父组件打开表规则弹窗。
  - 按钮文案由「收起 / 修改规则」改为「配置表规则」。
  - 包含/排除规则输入框 placeholder 文案优化（如 `v1.sys_.*` / `v1.temp_.*`）。
- `authDrShare.vue`：
  - 在 `<authColumns>` 上新增 `@openTableRuleDialog="handleOpenTableRuleDialogFromColumn"`。
  - 表规则弹窗 footer 取消按钮由直接关闭改为 `handleCancelTableRule`。
  - 新增 `isFromColumnPermission` 标记；新增 `handleOpenTableRuleDialogFromColumn`（关闭列权限对话框 → 标记 → 打开表规则对话框）、`handleCancelTableRule`（取消后若来自列权限则重新打开列权限对话框）、并在 `confirmTableRule` 保存后若来自列权限则重新打开列权限对话框。
---
## 后端设计
无后端代码变更。
---
## 实现记录
commit `808616a1`（主题：列权限配置的时候支持打开表权限配置弹窗，作者 czl，2026-02-04）：
- `authColumns.vue`：emit 增加 `openTableRuleDialog`；`toggleRuleEdit` 改为 emit；按钮文案与 placeholder 调整。
- `authDrShare.vue`：监听 `openTableRuleDialog`；新增 `isFromColumnPermission` 及 `handleOpenTableRuleDialogFromColumn` / `handleCancelTableRule`；`confirmTableRule` 增加回退到列权限对话框逻辑。
关键代码（authColumns 触发）：
```js
const emit = defineEmits(['confirm', 'cancel', 'ruleChange', 'openTableRuleDialog'])
const toggleRuleEdit = () => {
  emit('openTableRuleDialog', props.userData)
}
```
关键代码（authDrShare 处理）：
```js
const handleOpenTableRuleDialogFromColumn = async (userData) => {
  columnPermissionDialogVisible.value = false
  isFromColumnPermission.value = true
  await openTableRuleDialog(userData, 'includeTables')
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/3 17:30。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-001
---
