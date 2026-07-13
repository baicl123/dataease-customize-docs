# R260320017 API 设计

> 修复保存时候权限树显示为文件夹的问题（commit `12acfdab`）

## 接口变更说明

本需求为**纯前端**修复，未新增或变更任何后端接口。

### 相关前端逻辑

- 新增工具 `core/core-frontend/src/utils/utils.ts` 的 `filterFolderTreeNodes(nodes)`：递归过滤，仅保留文件夹类节点（`id==='0'` / `type` 为 `folder`/`superFolder` / `nodeType==='folder'`）。
- 应用于「剪切到 / 移动到 / 应用到大屏」等选择目标资源树的加载：`DeAppApply.vue`、`DeResourceGroupOpt.vue`、`dataset/form/CreatDsGroup.vue`、`datasource/form/CreatDsGroup.vue` 均在 `queryTreeApi` / `getDatasetTree` / `listDatasources` 返回后包一层 `filterFolderTreeNodes(res)`，使权限树只显示文件夹、不再把叶子资源误当文件夹。

