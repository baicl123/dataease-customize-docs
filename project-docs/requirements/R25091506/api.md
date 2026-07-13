# R25091506 API 设计

> 文件夹新增描述字段（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。复用文件夹保存/新建接口，仅扩展 `description` 字段。

### 受影响链路（无接口变化）

- 后端实体 `CoreDatasource`（CHG-021d）：新增 `description` 属性（约 35/123/126–127 行），`core_datasource` 表对应新增 `description` 列。
- 后端保存 `DatasourceServer`（CHG-021a~e）：文件夹保存/新建携带并持久化 `description`。
- 前端 `datasource/index.vue`（CHG-FE-006）：文件夹表单新增“描述”输入，随保存/新建请求提交（如 861/872/918/935/1049/1068/1140/1156 行），树节点详情展示（默认“暂无描述”）。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/datasource/dao/auto/entity/CoreDatasource.java`（CHG-021d）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
