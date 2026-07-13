---
需求编号: R251126003
任务名称: 登录校验角色（无角色拒绝登录）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/11/26 11:11
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2026年1月8日
commit-id:
  - 012673ef
updated: 2026-07-13
关联Change:
  - CHG-RUOYI
---
# R251126003 - 登录校验角色（无角色拒绝登录）
## 任务描述
登录 v2 时要检查用户/所属岗位/所属部门的角色，如果不属于任何一个角色，则拒绝登录。
## 背景
原登录流程仅查询用户与菜单权限，未强制校验角色归属。若某用户未被分配任何角色（如新建用户漏配角色），仍能登录，存在权限合规风险。需在登录时校验角色列表，无角色则拒绝。
## 目标
登录阶段查询用户角色，若角色列表为空则抛出业务异常、拒绝登录。
## 设计方案
- `SysUserMapper` 新增 `selectRolesByUserId(userId)`，联表 `sys_role`/`sys_user_role`/`sys_user`/`sys_dept` 查询去重角色列表。
- `SubstituleLoginServer.login` 在取得用户后调用 `requireUserRoles(userId)`，若 `roles` 为空则抛 `ServiceException` 拒绝登录。
## 数据库设计
无数据库结构变更（复用既有 `sys_role`/`sys_user_role` 表）。
## API设计
无新增或变更的 HTTP 接口（登录接口行为调整：无角色返回失败）。
## 前端设计
无前端逻辑变更。
## 后端设计
- `core/core-backend/src/main/java/io/dataease/modify/mapper/SysUserMapper.java`（CHG-RUOYI）：新增 `@Select` 注解的 `selectRolesByUserId`，联表查询用户角色列表。
- `core/core-backend/src/main/java/io/dataease/substitute/permissions/login/SubstituleLoginServer.java`：注入 `SysUserMapper`；新增私有方法 `requireUserRoles(userId)` 查角色并校验，空则抛 `ServiceException`；`login` 中用户存在时调用该校验。
## 实现记录
> 以下基于 `git show 012673ef`（commit message：`登录时校验角色，若角色为空，不允许登录`，作者 czl，2025-11-27）的真实改动：
- `SysUserMapper.java`：新增 `selectRolesByUserId(Long userId)`（`@Select` 联表 `sys_role`/`sys_user_role`/`sys_user`/`sys_dept`，`del_flag='0'`）。
- `SubstituleLoginServer.java`：注入 `sysUserMapper`；`login` 流程在 `user != null` 时调用 `requireUserRoles(user.getUserId())`；`requireUserRoles` 在 `roles == null || isEmpty()` 时抛 `ServiceException`。
## 测试与验收
- 未被分配任何角色的用户：登录被拒绝（提示无角色）。
- 正常分配角色的用户：登录成功。
- 回归：角色/岗位/部门归属用户的登录正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/substitute/permissions/login/SubstituleLoginServer.java`
