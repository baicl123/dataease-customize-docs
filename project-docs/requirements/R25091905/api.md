# R25091905 API 设计

> 删除数据源时级联删除授权表与授权列（任务分类：功能拓展与增强，已投产）

## 接口变更说明

本需求**未新增或变更**任何对外接口。仅在数据源删除的内部流程中增加授权数据级联清理（授权表 `sys_auth_dr_share` 行 + 列级授权记录）。

### 受影响链路（无接口变化）

- 删除主流程 `DatasourceServer.recursionDel`（约 1037 行）：负责数据源（含文件夹递归）删除；⚠️ 当前活动路径中 `sysAuthDrShareService.deleteDataSource(...)` 调用（约 1106 行）位于被注释的物理清理块内，需核实实际触发点。
- 授权清理核心 `SysAuthDrShareServiceImpl`（CHG-010）：`deleteAllDrAuth`（约 98 行）→ `deleteAllDrAuthWithVisited`（约 117 行）→ `deleteDataSourceInternal`（约 1279 行）；`deleteDataSource`（约 1269 行）同样进入 `deleteDataSourceInternal`。
  - `sysAuthDrShareMapper.deleteAuthTables(resourceId, userId)`：删除授权表行（授权表）。
  - `sysAuthDrShareMapper.selectColumnIds(...)` + `deleteAuthColumns(resourceId, userId, columnIdList)`：删除列级授权记录（授权列）。
- 移动路径 `DatasourceServer.move`（约 330 行）在移动时也调用 `deleteAllDrAuth`（约 382 行）复用同一清理逻辑。

详见 [README.md](README.md)。
