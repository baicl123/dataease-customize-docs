# R25090101 API 设计

> 数据源保存名称取消重名校验（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在 `DatasourceServer` 保存链路注释掉重名校验调用。

### 受影响链路（无接口变化）

- `DatasourceServer.save`（CHG-021a~e）：保存路径中的 `dataSourceManage.checkName(dataSourceDTO)` 被注释（约 442/840/849/854/862 行），取消保存时的名称重复校验，允许同名数据源。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
