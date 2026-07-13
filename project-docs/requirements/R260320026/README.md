---
需求编号: R260320026
任务名称: 系统设置管理员判定改为按角色判断
任务状态: 已投产
系统: BI
功能模块: 工作台
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/30 16:54
开发跟进人: 陈泽林
commit-id:
  - 6fb0b15c
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-020
---
# 系统设置管理员判定改为按角色判断
## 任务描述
系统设置里对"管理员"的判断，由原先"用户ID==1"硬编码，修改为按"角色为管理员（role_id=1）"进行判断。
## 背景
`getEngine` 等系统设置相关接口原以 `AuthUtils.getUser().getUserId().equals(1L)` 判定管理员，无法适配"角色管理员"模型（实际管理员是角色而非固定 uid=1）。需改为基于用户角色是否含管理员角色判断。
## 目标
系统设置（引擎/数据源相关）接口的管理员判定改为：当前用户角色集合中存在管理员角色（roleId 经 `SysRole.isAdmin` 判断）才放行。
## 设计方案
`EngineServer.getEngine/save/validate`（commit `6fb0b15c`，CHG-020）将 `userId.equals(1L)` 改为：`sysUserMapper.selectRolesByUserId(userId)` 取角色，若为空或均无管理员角色则抛"非管理员，无权访问"。
## 数据库设计
无（依赖 `sys_user_role` / `sys_role` 既有表）。
## API设计
无新增或变更接口（既有 `getEngine`/`save`/`validate` 行为调整）。
## 前端设计
- 无前端改动（后端判定调整）。
## 后端设计
- `core/core-backend/.../datasource/server/EngineServer.java`（约 30–80 行，commit `6fb0b15c`）：注入 `SysUserMapper`；三处管理员判定由 `userId==1` 改为角色管理员校验（CHG-020）。
## 实现记录
- commit `6fb0b15c`（getEngine修改为按角色管理员进行判断）：`EngineServer.java` +16/-4（注入 SysUserMapper，getEngine/save/validate 三处改角色判定）。
## 测试与验收
- 角色为管理员（roleId 经 SysRole.isAdmin）的用户可访问系统设置引擎接口；普通用户（非管理员角色）访问被拒"非管理员，无权访问"。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../datasource/server/EngineServer.java`（CHG-020）
