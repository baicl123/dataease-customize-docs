# R25042401 API 设计

> 新建文件夹后列表未刷新显示（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。问题在前端树/列表刷新逻辑与后端文件夹保存后的权限插入路径。

### 受影响链路（无接口变化）

- 数据源左侧树/列表（`core/core-frontend/src/views/visualized/data/datasource/index.vue`，CHG-FE-006）：新建文件夹成功后需显式刷新树/列表，使新节点可见。
- 后端 `DatasourceServer`（CHG-021a~e）：文件夹保存流程在约 495/498 行对“插入管理权限”有 `log.info/error` 记录，属同源代码路径；权限插入成功后触发前端刷新。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
