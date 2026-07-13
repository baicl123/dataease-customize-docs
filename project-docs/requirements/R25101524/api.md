# R25101524 - API 明细

> 本需求为纯前端文案修正（权限提示 `没有管理权限` → `没有管理或编辑权限`），**无后端接口变更**。

## 受影响前端逻辑
- `DeResourceTree.vue` `addOperation`：新建文件夹权限校验失败提示。
- `dataset/index.vue` `addOperation`：数据集新建文件夹权限校验失败提示。

均复用既有 `isCreator(resourceType, resourceId)` 接口（见 R25101106/api.md），仅调整失败时的 `ElMessage.error` 文案。
