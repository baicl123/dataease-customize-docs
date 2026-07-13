# R260312001 API 设计

> 修复数据源查看/管理权限设置（Excel 权限不同步 Oracle）（commit `a3f3e543`）

## 接口变更说明

本需求未新增接口，仅改变既有数据源权限接口的**保存/响应行为**。

### 变更接口（行为变化）

#### GET /system/authDrShare/list

数据源权限分页列表（基路径 `@RequestMapping("/system/authDrShare")`）。返回 `SysAuthDrShare` 列表，含 `authDetails` 字段。

- 变更点：在 `edit_perm` / `all_perm` 更新路径下，`authDetails` 现在直接取本次提交值 `share.getAuthDetails()`，不再与既有授权做「只升不降」的 `mergeAuthDetails` 合并。即把某用户从「查看」改为「管理」后，列表/详情中的 `authDetails` 准确反映本次选择。

#### GET /system/authDrShare/listAll

同上，全量列表返回的 `authDetails` 同步采用本次提交值。

### 移除的同步行为

- `updateExcelPermission`（编辑/管理权限更新路径）：删除原本「将 Excel 权限同步写入 Excel 对应 Oracle 存储」的逻辑（`resolveOracleDatasourceIdForExcelOrThrow` + `buildMergedOracleMirrorShare` + Oracle 镜像 `upsertPermAuthByMode`），仅保留 DataEase 资源级授权更新。

> 说明：以上 `authDetails` 取值策略与 Oracle 同步逻辑变化发生在 `SysAuthDrShareServiceImpl`，对外接口路径与签名不变。

