# R25042303 API 设计

> 新增数据源校验/保存报错补充日志（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在数据源“校验（validate）”与“保存（save）”链路的异常分支补充 `log.error` 日志。

### 受影响链路（无接口变化）

- `DatasourceServer`（CHG-021a~e）：在保存/校验异常分支增加 `log.error`，输出数据源 ID 与异常详情（含 495/498 文件夹权限、694/697 数据源权限、722/740 Excel 文件删除等相关日志点）。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
