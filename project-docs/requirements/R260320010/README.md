---
需求编号: R260320010
任务名称: 新增走Oracle逻辑的上传入口
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/23 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2026年4月9日
commit-id:
  - 5f6d239f
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-024
  - CHG-FE-002
  - CHG-FE-005
  - CHG-FE-006
  - CHG-FE-007
  - CHG-FE-META
---
# R260320010 - 新增走Oracle逻辑的上传入口
## 任务描述
来自腾讯文档：新增一个上传接口，走 oracle 逻辑，原本的走 H2。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：原先 Excel 上传统一走 H2 存储；现需要新增一个“上传”入口，其新建的 Excel 数据源走 Oracle 存储逻辑（大写表名、写 Oracle 路由），而原“本地 Excel/CSV”入口继续保留 H2 行为，二者在类型与存储引擎上清晰分流。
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
引入前端展示态类型 `ExcelUpload` 与后端真实类型 `Excel` 的映射：
- 前端“上传”入口提交 `type = ExcelUpload`，后端统一归一为 `Excel` 落库，避免扩大类型兼容面。
- 由 `resolveRequestedExcelStorageType` 决定存储引擎：`ExcelUpload` → ORACLE，其余 Excel 入口 → H2。
- 新建时仅 ORACLE 入口写 Oracle 路由（`upsertOracleRouteForNewExcel`），并按 storageType 决定 `deTableName` 大小写。
- 预览阶段提前避让已存在物理表名与同批次 sheet 表名（`ensurePreviewExcelTableNamesAvailable` / `buildAvailableExcelTableName`），保证首次拿到的随机表名即可保存。
- 新增 `GET /checkExcelTableName` 供前端实时校验表名合规且不重名。
- “最近使用”列表对 Oracle 路由的 Excel 回显为 `ExcelUpload`，避免错误归入“本地文件”分组。
涉及模块：数据源后端（`DatasourceServer`）、上传服务（`ChunkUploadServer`）、前端（入口/列表/表单/API）。
接口设计：见 [api.md](api.md)。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
- `core/core-frontend/src/api/datasource.ts`
- `core/core-frontend/src/components/icon-group/datasource-list.ts`
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelRemoteDetail.vue`
- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`
- `core/core-frontend/src/views/visualized/data/datasource/form/option.ts`
---
## 数据库设计
无数据库结构变更（依赖既有 Oracle 路由表，由 `ExcelStorageRouteManage` 维护）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource.ts`：新增 `ExcelUpload` 入口类型与相应 API。
- `DsTypeList.vue` / `option.ts` / `datasource-list.ts`：新增“上传”入口，走 Oracle 路由（FE-006 / FE-007）。
- `ExcelDetail.vue` / `ExcelRemoteDetail.vue` / `index.vue`：上传链路按 storageType 区分 H2 / Oracle 预览与保存。
- 国际化（FE-META）：新增上传入口相关键。
---
## 后端设计
- `DatasourceServer`：
  - 常量 `EXCEL_UPLOAD_TYPE = "ExcelUpload"`。
  - `normalizeExcelRequestType(type)`：`ExcelUpload` → `Excel`。
  - `resolveRequestedExcelStorageType(type)`：`ExcelUpload` → ORACLE，其余 → H2。
  - `save`：记录 `requestedExcelStorageType`；`normalizeExcelDeTableNames` 据 storageType 决定大小写；仅 ORACLE 时 `upsertOracleRouteForNewExcel`；预览后 `ensurePreviewExcelTableNamesAvailable`。
  - `update`：同样 `normalizeExcelRequestType`。
  - `checkRepeat`：归一化类型后判断。
  - 新增 `GET /checkExcelTableName(tableName, datasourceId?, storageType?)`：表名合规 + 不重名（编辑场景放行自身已占用表名）。
  - `/uploadChunkFile` 新增 `storageType` 参数；`resolvePreviewUpperCaseDeTableName(datasourceId, storageType)` 决定预览表名大小写。
  - `latestUse()`：Oracle 路由的 Excel 回显 `ExcelUpload`。
  - `listExcelEngineTableNames(datasourceId, storageType)`：统一新建/编辑场景读取引擎已存在表名（H2 / Oracle）。
- `ChunkUploadServer`（CHG-024）：上传链路配合 storageType 传递。
---
## 实现记录
commit `5f6d239f`：
- `DatasourceServer.java`：新增 `EXCEL_UPLOAD_TYPE`、`normalizeExcelRequestType`、`resolveRequestedExcelStorageType`、`checkExcelTableName`、`ensurePreviewExcelTableNamesAvailable`、`buildAvailableExcelTableName`、`resolvePreviewUpperCaseDeTableName`、`listExcelEngineTableNames(datasourceId, storageType)`；`/uploadChunkFile` 增加 `storageType`；`latestUse` 回显 `ExcelUpload`。
- `ChunkUploadServer.java`：上传链路适配 storageType。
- 前端：`datasource.ts`、`datasource-list.ts`、`DsTypeList.vue`、`ExcelDetail.vue`、`ExcelRemoteDetail.vue`、`index.vue`、`option.ts` 新增上传入口与 Oracle 路由分流。
- locales（en/tw/zh-CN）：新增上传入口相关键。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 罗春，测试完成日期 2026/4/1 17:38）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
