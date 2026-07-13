# R260320010 API 设计

> 新增走Oracle逻辑的上传入口（commit `5f6d239f`）

## 接口变更说明

新增“上传”入口的表名实时校验接口，并对既有上传预览接口增加存储引擎参数，使新建 Excel 可按 Oracle / H2 分流。

### 接口清单

- **GET** `/datasource/checkExcelTableName`（新增）
  - 入参：`tableName`（必填）、`datasourceId`（可选，编辑场景传入后放行自身已占用表名）、`storageType`（可选，新建场景区分 H2 / Oracle）
  - 返回：`boolean`（表名是否可用）
  - 校验：表名须匹配 `EXCEL_TABLE_NAME_PATTERN`；不与引擎已存在表名（H2 / Oracle 按 storageType 或历史路由）冲突；编辑场景允许继续使用当前数据源自身已占用的表名。
- **POST** `/datasource/uploadChunkFile`（既有，参数扩展）
  - 新增可选参数：`storageType`（String，新建场景目标存储引擎 H2 / ORACLE）。
  - 行为变化：预览阶段依据 `resolvePreviewUpperCaseDeTableName(datasourceId, storageType)` 决定 `deTableName` 大小写，并调用 `ensurePreviewExcelTableNamesAvailable` 提前避让已存在表名与同批次 sheet 表名。

### 前端调用

- `datasource.ts` 新增 `ExcelUpload` 入口类型与相应 API（含 `checkExcelTableName`）。
- `DsTypeList.vue` / `option.ts` / `datasource-list.ts` / `ExcelDetail.vue` / `ExcelRemoteDetail.vue` / `index.vue`：上传入口区分 H2 / Oracle 预览与保存。

### 类型映射（无新表/无 DB 变更）

- 前端展示态 `ExcelUpload` → 后端落库真实类型 `Excel`（`normalizeExcelRequestType`）。
- `resolveRequestedExcelStorageType`：`ExcelUpload` → ORACLE，其余 Excel 入口 → H2。

