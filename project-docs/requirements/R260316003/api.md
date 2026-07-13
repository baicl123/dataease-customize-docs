# R260316003 API 设计

> 数据集行列权限独立授权（不挂用户到数据集）（commit `20a64cfd`）

## 新增接口

### GET /datasetRowPermissions/listPermissionTargets

分页查询当前数据集下「已配置过行权限或列权限」的授权对象列表。数据来源为**行权限表 ∪ 列权限表**，而非 `sys_auth` 资源授权表，因此给对象单独配置行/列权限不会将其挂到数据集资源授权上（不会让其看到数据集）。

请求参数（query，映射到 `SysAuthShare`）：

| 参数 | 说明 |
| --- | --- |
| datasetId | 数据集 ID（必填，限定查询范围） |
| keyword | 关键字搜索：账号 / 姓名 / 部门 / 岗位 / 类型中文名（可选） |
| pageNum / pageSize | 手动分页参数（后端 `LIMIT getOffset(), pageSize`） |

响应（`TableDataInfo`）：

```json
{
  "rows": [
    {
      "id": 123,
      "targetType": "user|dept|role",
      "targetId": "...",
      "hasRowPermission": true,
      "hasColumnPermission": false
    }
  ],
  "total": 12
}
```

- `hasRowPermission` / `hasColumnPermission`：由 `SysAuthShare` 聚合字段标识该对象是否仅有行权限 / 仅有列权限 / 两者皆有。

前端封装（`core/core-frontend/src/components/modify/shareComponent.vue`）：调用该接口分页展示「行列权限对象」弹窗，带关键字搜索。

### POST /datasetRowPermissions/deletePermissionTarget

删除指定对象在当前数据集上的**全部行权限与列权限**（不影响 `sys_auth` 资源授权）。

请求体（`DataSetRowPermissionsTreeDTO`）：

```json
{
  "datasetId": 123,
  "targetType": "user",
  "targetId": "..."
}
```

响应：`int`（受影响行数）。

