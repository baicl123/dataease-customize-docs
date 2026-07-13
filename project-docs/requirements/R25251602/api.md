# R25251602 API 设计

> 数据源授权有提示表清单（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求未新增独立控制器，而是**复用**数据源授权控制器 `SysAuthDrShare` 的表清单能力：授权弹窗对数据源类型展示 include/exclude 表清单，并可通过 `updatePermTables` 更新。

### 复用/变更接口

- `POST /system/authDrShare/updatePermTables`（`updatePermTables`）：更新某数据源授权的 include/exclude 表清单范围。
- `POST /system/authDrShare/addPermAuth`（`addPermAuth`）：新增授权时，`SysAuthDrShareServiceImpl` 通过 `mergeCsvValues` 合并 include/exclude 表（约 526–527 行）。

### 受影响链路（前端表清单提示）

- `authDrShare.vue`：当 `isDatasource` 为 true 时渲染 `include` / `exclude` 表清单列（约 80、93 行，`table-rule-cell`），直观提示并编辑表级授权范围；并提供列权限入口。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010，`updatePermTables` 138 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010，`mergeCsvValues` 约 526–527 行）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001，表清单列）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002，`updatePermTables`）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
