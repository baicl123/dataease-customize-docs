# R25251605 API 设计

> 移动数据源不校验重名（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅明确 `DatasourceServer.move` 不做重名校验（设计如此）。

### 受影响链路（无接口变化）

- `DatasourceServer.move`（约 330 行，CHG-021a~e）：仅校验目标目录 `pid` 合法性（目录必选、不能移动到自身/自身子孙），**不调用** `checkRepeat` / 重名校验。
- `DatasourceServer.checkRepeat`（约 218 行）：独立的重名检查端点，移动流程不调用。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
