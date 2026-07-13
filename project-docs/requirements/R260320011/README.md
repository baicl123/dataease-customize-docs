---
需求编号: R260320011
任务名称: Excel追加/新建/替换走安全逻辑
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/23 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2026年4月9日
commit-id:
  - ba4cf988
updated: 2026-07-10
关联Change:
  - CHG-020
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-024
---
# R260320011 - Excel追加/新建/替换走安全逻辑
## 任务描述
来自腾讯文档：追加和新建和替换走安全逻辑。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：原 Excel 新建/追加/替换在数据源保存链路中以内联方式直接建表、导数，缺乏原子性与失败补偿，容易出现“建表成功但导数失败、残留脏表”或“替换时直接覆盖正式表导致数据丢失”的风险。本需求把追加/新建/替换统一下沉到基于 staging / backup / 正式表切换的安全流程，并提供底层原子工具方法。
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
在 `H2DatabaseUtils` / `OracleDatabaseUtils` 中补齐安全原子操作，并把 Excel 建表/导数流程统一切换为“先 staging、再切换”的安全模式：
- 底层原子方法：`tableExists`（名称归一后查 metadata）、`dropTableIfExists`（H2 用 `IF EXISTS`；Oracle 捕获 `ORA-00942`）、`renameTable`（staging/backup/正式表切换）、`appendFromTable`（单事务 `INSERT...SELECT` 仅导入 checked 字段，失败回滚）。
- `DatasourceServer.save`：新建 Excel 的建表/导数/失败清理统一委托 `datasourceSyncManage.importNewExcelData(savedDatasource)`（createMode），删除原内联 `createExcelTable` 循环与 `extractExcelData` 调用；保存后回查落库对象再导入。
- `ChunkUploadServer`：旧“直传直入库”分支整体注释停用（默认走“上传→预览→保存统一入库”），保留历史语义说明；其补偿删除逻辑依赖新增的 `tableExists` / `dropTable`。
- `DatasourceSyncManage`：追加/新建/替换流程重构为基于 staging / backup / 正式表的安全切换（详见 CHG-021a~c）。
涉及模块：工具类（`H2DatabaseUtils` / `OracleDatabaseUtils`）、数据源后端（`DatasourceServer`）、上传服务（`ChunkUploadServer`）、同步管理（`DatasourceSyncManage`）、存储路由（`ExcelStorageRouteManage`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/utils/H2DatabaseUtils.java`
- `core/core-backend/src/main/java/io/dataease/utils/OracleDatabaseUtils.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
- `core/core-backend/src/main/java/io/dataease/datasource/manage/DatasourceSyncManage.java`
- `core/core-backend/src/main/java/io/dataease/datasource/manage/ExcelStorageRouteManage.java`
---
## 数据库设计
无数据库结构变更（复用既有 Excel 引擎表与 Oracle 路由表）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（行为变化体现在后端导入链路）。
---
## 后端设计
- `H2DatabaseUtils` / `OracleDatabaseUtils` 新增：
  - `tableExists(name)`：归一化对象名（去反引号 / 按大写 + schema）后查 `getTables` metadata。
  - `dropTableIfExists(name)`：H2 `DROP TABLE IF EXISTS ...`；Oracle 执行 `DROP TABLE` 并吞掉 `ORA-00942`。
  - `renameTable(src, tgt)`：`ALTER TABLE ... RENAME TO ...`。
  - `appendFromTable(target, source, fields)`：仅 `isChecked()` 字段参与列映射；单事务 `INSERT INTO target (cols) SELECT cols FROM source`，失败回滚。
- `DatasourceServer.save`：新建 Excel 改为 `datasourceSyncManage.importNewExcelData(savedDatasource)`；保存后 `deleteExcelFilesAfterImport`。
- `ChunkUploadServer`：旧自动入库分支注释停用，保留 `tableExists` 补偿删除说明。
- `ExcelStorageRouteManage.upsertOracleRouteForNewExcel`：补充 Javadoc（不存在则插入 ORACLE、已存在非 ORACLE 则更新、已是 ORACLE 则不动）。
---
## 实现记录
commit `ba4cf988`：
- `H2DatabaseUtils.java`：新增 `tableExists` / `dropTableIfExists` / `renameTable` / `appendFromTable` 及 `normalizeObjectName`。
- `OracleDatabaseUtils.java`：同上四个方法（Oracle 适配：大写 schema、ORA-00942 容错）。
- `DatasourceServer.java`：新建 Excel 建表/导数下沉到 `datasourceSyncManage.importNewExcelData`，删除内联 `createExcelTable` 循环。
- `ChunkUploadServer.java`：旧直传直入库分支注释停用。
- `DatasourceSyncManage.java` / `ExcelStorageRouteManage.java`：安全追加/新建/替换与 Oracle 路由维护。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
