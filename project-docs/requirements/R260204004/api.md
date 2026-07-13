# R260204004 API 设计

> 列权限配置一键打开表权限配置（commit `808616a1`）

## 接口变更说明

本需求不新增或变更任何后端接口，仅前端两个弹窗组件之间的交互联动。

## 前端事件流

1. `authColumns.vue` 中「配置表规则」按钮触发 `emit('openTableRuleDialog', props.userData)`。
2. `authDrShare.vue`（父，承载表规则弹窗）监听 `@openTableRuleDialog="handleOpenTableRuleDialogFromColumn"`：
   - 关闭列权限对话框（`columnPermissionDialogVisible = false`）。
   - 置 `isFromColumnPermission = true`。
   - 调用 `openTableRuleDialog(userData, 'includeTables')` 打开表规则弹窗。
3. 用户在表规则弹窗「取消」（`handleCancelTableRule`）或「确认」（`confirmTableRule`）后：
   - 若 `isFromColumnPermission` 为真，则重新打开列权限对话框（`columnPermissionDialogVisible = true`），保持操作链路回到原点。
   - 重置 `isFromColumnPermission = false`。

无接口契约变化，仅组件内状态与事件传递。
