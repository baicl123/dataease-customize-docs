# R251124002 API 设计

> 数据集预览/统计支持临时 SQL 变量参数，只对当前预览与导出生效，不保存。

## 接口变更说明

新增 2 个 POST 接口（在原有 `previewData` / `getDatasetTotal` 之外，不影响旧链路）：

### 1. 带参数预览数据集
- **方法/路径**：`POST /datasetTree/getWithParams`
- **请求体**：`{ "id": number, "sqlVariableDetails": string }`（`sqlVariableDetails` 为变量配置 JSON 字符串）
- **响应**：`DatasetGroupInfoDTO`（含 `data` / `sql` / `total`）
- **实现**：`DatasetTreeServer#getWithParams` → 将变量注入 union 各节点 `currentDs.sqlVariableDetails` → `DatasetDataManage.previewDataWithLimit`
- **前端**：`getDatasetPreviewWithParams`（`api/dataset.ts`）

### 2. 带参数统计总数
- **方法/路径**：`POST /datasetData/getDatasetTotalWithParams`
- **请求体**：`{ "id": number, "sqlVariableDetails": string }`
- **响应**：`Long`（符合条件的总条数）
- **实现**：`DatasetDataServer#getDatasetTotalWithParams` → `DatasetDataManage.getDatasetCountWithWhere`
- **前端**：`getDatasetTotalWithParams`（`api/dataset.ts`）

## 受影响链路
- 前端入口：`dataset/index.vue` 参数设置抽屉 → `queryByParm()` 同时调用上述两接口。
- 后端复用：union SQL 生成、行权限树、Provider 重建 SQL 等既有逻辑，仅新增"变量注入"环节。
- 无数据库表/字段变更；无旧接口签名或行为变更。
