# R25102402 - API 明细

> 本需求为前端交互 bug（数据源列权限配置处"表名旁按钮无效"），**无后端接口签名变更**。

## 数据源列权限/表规则相关接口
- 前端：`core/core-frontend/src/components/modify/authDrShare.vue`（数据源列权限配置 UI，4120 行）。
  - 表名输入：`includeTables` / `excludeTables` 的 `el-input` 带 `@click="openTableRuleDialog(scope.row, 'includeTables'|'excludeTables')"`（打开表规则弹窗，即"表名旁按钮"最可能的所指）。
  - 列权限按钮：每行 `el-button @click="openColumnPermissionDialog(scope.row)"`（第 105–111 行），打开列权限配置弹窗。
  - 批量配置：`openBatchTableRuleDialog` / `openBatchColumnConfig`。
- 接口封装：`src/api/authDrShare.js` / `src/api/batchAuthShare.js`（列权限/表规则保存与查询）。

## 数据质量说明
- 关联 commit `056a2786` 在本地代码仓不存在（`git cat-file` 报 `Not a valid object name`），无法定位确切修复点与 diff。上述为当前代码中表名旁按钮的事件绑定位置，具体失效 handler 待据正确 commit 确认。
