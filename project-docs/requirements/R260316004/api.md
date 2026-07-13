# R260316004 API 设计

> 工作台和右上角新增用户的角色信息（commit `9c2f0be0e`）

## 接口变更说明

本需求**未新增或变更**任何接口。角色信息来自既有「获取用户信息」接口在登录后返回的 `user.roles` 字段。

### 依赖的既有接口（数据契约）

登录 / 获取用户信息接口（如 `/user/getInfo` 或等价登录态接口）返回的 `user` 对象需包含 `roles` 数组，每项结构：

```json
{
  "user": {
    "roles": [
      { "roleId": "1", "roleName": "管理员" },
      { "roleId": "2", "roleName": "普通用户" }
    ]
  }
}
```

前端处理链路：

1. `userInfo.ts`（`userInfo` store）的 `setUser`：解析 `res.data.user.roles`，写入 `user.roles`（roleId 数组）与 `user.roleNames`（roleName 数组）。
2. `user.ts`（`user` store）新增 `getRoles()` / `getRoleNames()` getter，并写入/清除 `wsCache` 缓存。
3. `AccountOperator.vue`（右上角）与 `workbranch/index.vue`（工作台）通过 `userStore.getRoleNames` 渲染 `role: <角色名>`。

> 说明：本需求仅前端解析与展示；若后端用户接口未返回 `roles`，需先确认后端契约（源码即真理，本次提交未改动后端）。

