# R25110604 - API 明细

## 子任务① Excel→H2（数据源）

### Excel 数据源同步/导入相关（DatasourceApi 系列）
- `extractExcelData` / `importNewExcelData` / `createExcelTable`：接口签名未变，内部存储引擎由 MySQL 改为 **H2**。
- 关键实现：`DatasourceSyncManage.createExcelTable(...)` 通过 `H2EngineProvider` 生成 SQL、交由 `H2DatabaseUtils.executeUpdate` 在 H2（`jdbc:h2:tcp://localhost:9092/test`）中建表并写入。
- 新增工具类：`io.dataease.utils.H2DatabaseUtils`（Spring `@Component`，直接 JDBC 操作 H2）。

### H2 数据源配置（application-standalone.yml）
详见 [db.sql](db.sql)（记录配置片段，无 DDL）。

## 子任务② 批量权限去行列权限（前端）
- 批量权限配置相关接口（分享/权限保存）未变，仅前端 `shareComponent.vue` 控制行列权限配置项可见性（`resourceType === 'dataset'` 时显示）。
