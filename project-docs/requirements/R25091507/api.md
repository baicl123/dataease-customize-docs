# R25091507 API 设计

> 子级目录权限标识继承（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅前端树构建时递归为子级目录打“公共/授权/私有”类型标识，使子级目录正确继承上级权限标识。

### 受影响链路（无接口变化）

- `datasource/index.vue`（CHG-FE-006）：
  - `addAuthorizedDataSourceFlag(nodes, parentTypeFlag)`（约 658 行）为节点打类型标识，并对 `node.children` 递归（约 692–693 行）下传 `parentTypeFlag`，子级目录继承父级 superFolder 标识。
  - 在树加载/刷新处调用（约 731/734/741 行），确保整棵树的子级目录均具备对应权限判定标识。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
