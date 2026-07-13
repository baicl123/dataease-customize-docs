# R25042304 API 设计

> 导入本地数据源上传失败补充操作日志（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在“导入本地数据源/上传文件”链路的失败分支补充操作日志。

### 受影响链路（无接口变化）

- 上传服务 `ChunkUploadServer`（CHG-024）：上传/分片合并失败分支补充 `log.error` 操作日志。
- 数据源后端 `DatasourceServer`（CHG-021a~e）：导入链路失败路径补充日志。
- Excel 前端 `ExcelDetail.vue`（CHG-FE-007）：上传失败时在交互层给出反馈。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`（CHG-024）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`（CHG-FE-007）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
