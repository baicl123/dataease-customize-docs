# R260403002 - API 明细

## 新增接口：行列权限批量删除

### `POST /datasetRowPermissions/batchDeletePermissionTargets`
批量删除多个对象在**指定数据集**上的全部行权限与列权限（不影响资源基础授权）。

**Controller**：`io.dataease.modify.controller.DatasetRowPermissionsController`
**Service**：`DatasetRowPermissionsService.batchDeletePermissionTargets(...)`

**请求体**（`SysAuthShareRequest`）：
```json
{
  "resourceId": "<数据集ID>",
  "sysAuthShares": [
    { "authObjType": "user|dept|role", "authObjId": "<对象ID>", ... },
    ...
  ]
}
```

**响应**：`int` —— 受影响行数（所有对象在行权限表 + 列权限表的删除行数之和）。

**行为约定**：
- 仅删除选中对象在该数据集上的行/列权限配置，不触碰 `sys_auth_share` 资源基础授权。
- 事务内循环复用单对象删除逻辑 `deletePermissionTarget(...)`，保证批量与单删语义一致。
- 请求校验：`sysAuthShares` 为空或 `resourceId` 为空 → 抛 `IllegalArgumentException`。

**权限**：需具备该数据集的管理/行列权限配置权限（与单对象删除同源，CHG-013/CHG-015）。
