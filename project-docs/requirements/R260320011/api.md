# R260320011 API 设计

> Excel追加/新建/替换走安全逻辑（commit `ba4cf988`）

## 接口变更说明

本需求**未新增或变更**任何 HTTP 接口，仅在底层工具类补齐安全原子操作，并把 Excel 建表/导数流程统一切换为 staging / backup / 正式表切换的安全模式。

### 受影响内部链路（无接口变化）

- `H2DatabaseUtils` / `OracleDatabaseUtils` 新增：
  - `tableExists(name)`：归一化对象名后查 metadata 判断表是否存在。
  - `dropTableIfExists(name)`：H2 用 `DROP TABLE IF EXISTS`；Oracle 捕获 `ORA-00942` 视为“表不存在”可接受的兜底。
  - `renameTable(src, tgt)`：`ALTER TABLE ... RENAME TO ...`（staging / backup / 正式表之间切换）。
  - `appendFromTable(target, source, fields)`：单事务 `INSERT...SELECT` 仅导入 `isChecked()` 字段，失败回滚。
- `DatasourceServer.save`：新建 Excel 的建表/导数/失败清理统一委托 `datasourceSyncManage.importNewExcelData(savedDatasource)`（createMode），删除原内联 `createExcelTable` 循环与 `extractExcelData` 调用；保存后回查落库对象再导入。
- `ChunkUploadServer`：旧“直传直入库”分支整体注释停用（默认走“上传→预览→保存统一入库”），保留 `tableExists` 补偿删除说明。
- `DatasourceSyncManage`：追加/新建/替换流程重构为基于 staging / backup / 正式表的安全切换（详见 CHG-021a~c）。

