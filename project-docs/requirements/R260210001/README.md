---
需求编号: R260210001
任务名称: Excel 上传存储路由优化（core_excel_storage_route）
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 性能优化
优先级: 5
登记人: 陈泽林
登记日期: 2026/2/10
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id: []
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-021
---
## 任务描述
优化 Excel 上传性能：将 Excel 在 Oracle 的存储路由改为 `core_excel_storage_route` 表管理，避免每次上传重复探测/建表开销。
## 背景
Excel 数据源上传后，系统需决定实际落库引擎（H2 或 Oracle）。早期每次上传都即时探测存储类型，性能与一致性不佳。引入路由表统一记录"每个 Excel 数据源 → 存储类型"的映射。
## 目标
新增 `core_excel_storage_route` 路由表，上传时通过路由解析存储类型，减少重复判断，提升上传性能与可维护性。
## 设计方案
- 新增路由表 `core_excel_storage_route(datasource_id, storage_type, PRIMARY KEY(datasource_id))`。
- 新建 Excel 数据源时写入/更新 Oracle 路由记录；上传与预览时通过 `datasource_id` 解析存储类型。
## 数据库设计
表 `core_excel_storage_route`（CSV 备注中的 DDL）：
```sql
CREATE TABLE core_excel_storage_route (
  datasource_id BIGINT NOT NULL,
  storage_type VARCHAR(16) NOT NULL,
  PRIMARY KEY (datasource_id)
);
```
## API设计
无新增或变更的 HTTP 接口（存储路由为内部机制，上传/预览接口签名不变，内部改用路由解析）。
## 前端设计
无前端交互变更（上传组件行为不变，仅后端路由解析）。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/manage/ExcelStorageRouteManage.java`
- `resolveStorageType(Long datasourceId)`（约 20 行）：`selectById(datasourceId)` 读取路由，返回 H2 / ORACLE。
- `upsertOracleRouteForNewExcel(Long datasourceId)`（约 47 行）：新建 Excel 数据源时，不存在则 `insert`（`core_excel_storage_route`），已存在非 Oracle 则更新为 ORACLE。
文件：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
- 引入 `ExcelStorageRouteManage`（约 4、37 行）。
- 上传/预览时（约 420-422 行）通过 `excelStorageRouteManage.resolveStorageType(datasourceId) == StorageType.ORACLE` 决定表名大小写策略与落库引擎；`createTableSql(tableName, fields, null)`（约 310 行）生成建表 SQL。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `ExcelStorageRouteManage.java` / `ChunkUploadServer.java` 源码现状与 CSV 备注 DDL 推断。
- 当前 `core_excel_storage_route` 路由表与 `upsertOracleRouteForNewExcel` / `resolveStorageType` 已落地，Excel 上传改用路由解析存储类型。
## 测试与验收
- 新建 Oracle 存储的 Excel 数据源：路由表写入 `storage_type=ORACLE`。
- 上传/预览：落库引擎按路由正确选择 Oracle / H2，性能较改造前提升。
- 回归：H2 存储的 Excel 数据源不受影响。
## Review记录:
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/manage/ExcelStorageRouteManage.java`
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
