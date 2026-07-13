# R25101522 - API 明细

## POST /deleteUserAuth（权限分享删除）

- 实现：`SysAuthShareController.remove(@RequestBody SysAuthShareRequest)` → `sysAuthShareService.remove(sysAuthShareRequest)`。
- 本需求变更：在 `remove` 内、`sysAuthShareMapper.deleteUserAuth` 之前新增 `checkAdminCountBeforeDelete` 校验。
- 校验逻辑：
  - `sysAuthShareMapper.countAdminsByResourceId(resourceId)` 取当前管理员数；为 0 直接放行。
  - 遍历待删记录，按 `authObjType`（user/post/dept/role）查 `getCurrentAuthDetails`，`==4` 计为管理员。
  - 若 `currentAdminCount - adminToDeleteCount <= 0` → 抛 `RuntimeException("不能删除所有管理员，至少需要保留一个管理员")`。
- 数据库：复用 `sys_auth_share` 相关表，无表结构变更。
