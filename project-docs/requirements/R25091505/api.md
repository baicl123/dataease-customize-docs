# R25091505 API 设计

> 取消公共/授权/私有数据源分类（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅调整数据源树中“公共/授权/私有”三类特殊数据源的分类展示/识别处理。

### 受影响链路（无接口变化）

- `datasource/index.vue`（CHG-FE-006）：
  - `AUTHORIZED_DATASOURCE_CONFIG`（约 635–645 行）仍定义 `authorizedSuperFolders:['授权数据源']` / `publicSuperFolders:['公共数据源']` / `privateSuperFolders:['私有数据源']` 及对应固定 ID `-1002L`/`-1003L`/`-1001L`。
  - `addAuthorizedDataSourceFlag`（约 658 行）递归为树节点打类型标识，子节点继承（见 R25091507）。

> ⚠️ 待核实：当前源码仍保留上述三类 superFolder 配置，需人工确认“取消”具体收口方式（仅前端隐藏入口 / 不再允许新建 / 后端识别逻辑变更）；本 api.md 以源码现状记录。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
