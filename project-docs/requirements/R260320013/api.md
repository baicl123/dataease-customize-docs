# R260320013 API 设计

> 数据源批量配置权限支持按资源批量提交。新增后端批量接口，将同一数据资源下的多个授权对象一次性提交。

## 接口变更说明

新增接口：`POST /system/authDrShare/updateBatchAllPerm`

该接口替代前端原先对勾选对象逐个调用 `updateAllPerm` 的方式，按 `dataResourceId` 聚合多个授权对象顺序执行 insert / update，并返回汇总结果。

### 1. 批量更新数据源表权限及基础权限

- **URL**：`/system/authDrShare/updateBatchAllPerm`
- **Method**：`POST`
- **Content-Type**：`application/json`

**请求体 schema**（精简）：

```json
{
  "dataResourceId": "数据源资源ID（必填）",
  "sysAuthDrShares": [
    {
      "id": "既有授权记录ID（更新时必填，新增时可为空）",
      "authObjType": "user | dept | post | role",
      "userId": "用户ID（authObjType=user 时填）",
      "deptId": "部门ID（authObjType=dept 时填）",
      "postId": "岗位ID（authObjType=post 时填）",
      "roleId": "角色ID（authObjType=role 时填）",
      "dataResourceId": "数据源资源ID",
      "includeTables": "include 表清单",
      "excludeTables": "exclude 表清单",
      "isTopLevel": "是否顶级管理员（true 时做管理员数量校验）",
      "authDetails": "基础权限明细"
    }
  ]
}
```

**响应示例**：

```json
{
  "code": 200,
  "msg": "批量更新成功",
  "data": {
    "total": 5,
    "success": 5,
    "failed": 0,
    "errors": []
  }
}
```

- 全部成功：`msg="批量更新成功"`
- 部分失败：`msg="批量更新完成，存在部分失败记录"`，`data.errors` 含每条失败原因（如 `authObjType=post, message=...`）
- 全部失败：`msg="权限配置失败，所有用户都未能成功更新"`

**受影响链路**：

- 前端 `authDrShare.vue` → `confirmBatchConfig` → `api/authDrShare.js#updateBatchAllPerm`
- 后端 `SysAuthDrShareController#updateBatchAllPerm` → `SysAuthDrShareService#insertPermAuth` / `updateAllPerm` / `selectCount` / `checkAdminCountBeforeUpdate`
- 自定义列权限仍走既有单条 `saveColumnPermissions`，不在本接口内。
