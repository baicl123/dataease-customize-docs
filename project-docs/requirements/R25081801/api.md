# R25081801 API 设计

> 数据源新增 Hive(Hadoop) 类型（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。新增一种数据源类型 “Hive（Apache Hive）”，纳入既有数据源类型体系（复用保存/校验/连接接口）。

### 受影响链路（无接口变化）

- 前端类型定义 `option.ts`：`type:'hive', name:'Apache Hive', catalog:'DL'`（约 126 行，CHG-FE-007），进入 `typeList` 渲染。
- 前端类型列表 `DsTypeList.vue`（CHG-FE-006）：按 `typeList` 展示 Hive 类型并做权限过滤。
- 后端类型枚举 `type/Hive.java`（CHG-022）：Hive 数据源类型定义。
- 后端连接处理 `DatasourceServer`（CHG-021a~e）：Hive 的校验/保存/获取复用既有数据源分支；Hive 数据集/联合查询走 Calcite/Hadoop 引擎（`CalciteProvider` 含 hadoop 引用，CHG-021b 相关）。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/form/option.ts`（CHG-FE-007）
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`（CHG-FE-006）
- `core/core-backend/src/main/java/io/dataease/datasource/type/Hive.java`（CHG-022）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
