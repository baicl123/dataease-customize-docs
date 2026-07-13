# R251126003 - API 设计

受影响接口：
- `POST /login/localLogin` —— substitute 登录入口（SubstituleLoginServer.localLogin）

变更说明：
- 未新增路由。在既有登录流程中插入角色校验：用户通过凭证校验后、生成 token 前调用 `requireUserRoles(userId)`。
- 若用户未分配任何角色（用户/岗位/部门均无可展开角色），抛出业务异常 `用户未分配任何角色`，拒绝登录（前端表现为登录失败）。

新增数据访问：
- `SysUserMapper.selectRolesByUserId(Long userId)`：按用户 ID 查角色列表（关联 sys_user_role）。无表结构变更。
