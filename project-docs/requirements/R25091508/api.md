# R25091508 API 设计

> 数据源拖拽需拖拽双方均为管理员（任务分类：功能拓展与增强，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在前端拖拽守卫与后端移动/权限效验逻辑中增加“拖拽双方均须为管理员”的约束。

### 受影响链路（无接口变化）

- 数据源树拖拽放置：`datasource/index.vue` 的 `allowDrop` / `handleDrop` / `dragBeforeTreeState`（约 1094、1104–1120、1728 行）在拖拽放置前校验源节点与目标节点的管理员权限，非双方管理员则禁止拖拽。
- 后端移动：`DatasourceServer.move`（约 330 行）及移动前权限判断 `isCreatorAndManager`（约 350、354 行）；移动到根目录时继承顶层文件夹权限（`insertAllPermAuth` 约 403 行），移动时清理其它用户权限 `deleteAllDrAuth`（约 382 行）。
- 相关授权服务：`SysAuthDrShareServiceImpl`（CHG-010）、`authDrShare.vue` / `authDrShare.js`（CHG-FE-001 / CHG-FE-002）。

详见 [README.md](README.md)。
