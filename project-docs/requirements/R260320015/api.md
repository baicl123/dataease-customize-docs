# R260320015 API 设计

> 支持按文件夹整体导出数据集迁移 SQL。

## 接口变更说明

新增 1 个 GET 接口：

### 文件夹迁移导出
- **方法/路径**：`GET /userInfo/downloadDatasetFolder?id={folderId}`
- **请求参数**：`id`（文件夹节点 ID，query 参数）
- **响应**：`application/octet-stream`（Blob，`text/plain` 内容，文件名 `{folderId}_folder.txt`，`Content-Disposition` 携带）
- **实现**：`UserInfoController#downloadDatasetFolder` → `SysAuthShareService.downloadDatasetFolder` 递归收集文件夹子树所有数据集，生成 `core_dataset_group` / `core_dataset_table` / `core_dataset_table_field` 三表迁移 SQL 合并写出。
- **前端**：`getUserInfo.ts` 的 `downloadDatasetFolder`（`responseType: 'blob'`）；`dataset/index.vue` 的 `exportDatasetFolderInfo` → `triggerMigrationDownload`。

## 受影响链路
- 复用既有 `downloadDataset` 的 SQL 收集逻辑（重构为 `appendDatasetSql` + `writeDatasetDownloadResponse`）。
- 前端仅对 `nodeInfo.nodeType === 'folder'` 且在 `datasetMigrate` 权限下显示"迁移文件夹"按钮。
- 无数据库表/字段变更；无旧接口签名或行为变更（单数据集导出行为保持一致，仅修正响应头为 `text/plain`）。
