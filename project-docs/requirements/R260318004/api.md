# R260318004 API 设计

> 数据集下新增刷新缓存按钮（commit `d8869882`）

## 接口变更说明

新增按 schema 精确刷新数据源表缓存的接口；无 schema 的数据源继续复用既有整库刷新接口。

### 接口清单

- **POST** `/datasource/refreshSchemaCache`
  - 入参（body）：`{ "datasourceId": Long, "schema": String }`（均允许为空）
  - 返回：`boolean`（是否删除到对应缓存键）
  - 说明：从请求取 `datasourceId` 与 `schema`，委托既有 `refreshSchemaCache(Long, String)` 删除 `CACHE_PREFIX + datasourceId` 对应缓存键；支持 schema 的数据源（Oracle / MySQL 等）按 schema 精确失效。
- **GET** `/datasource/refreshCache/{id}`（既有，未变更）
  - 说明：不支持 schema 的数据源（Excel / 文件类）整库刷新兜底，前端在“未选中 schema”时调用。

### 前端调用

- `core/core-frontend/src/api/datasource.ts` 新增 `refreshSchemaCache(data)` → `POST /datasource/refreshSchemaCache`。
- `AddSql.vue` / `dataset/form/index.vue`：已选数据源时显示刷新按钮，按是否选中 schema 选择调用 `refreshSchemaCache`（带 schema）或 `refreshCache`（整库）。

