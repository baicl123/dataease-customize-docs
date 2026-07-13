---
需求编号: R260316004
任务名称: 工作台与右上角新增用户角色信息
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2026/3/16 14:58
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - 9c2f0be0e
updated: 2026-07-13
关联Change:
  - CHG-FE-010
  - CHG-FE-008
---
# R260316004 - 工作台与右上角新增用户角色信息
## 任务描述
在工作台和右上角新增用户的角色信息（登录用户信息区展示当前用户所属角色）。修改后若角色变化必须重新登录才生效。
## 背景
用户登录信息区仅展示用户名/部门/岗位，未展示角色，用户无法直观知道自己所属角色；需在用户信息 store 中补充角色信息并展示。
## 目标
在用户信息 store 增加 `roles`/`roleNames`，并在工作台与右上角用户卡片展示角色名称。
## 设计方案
- `userInfo.ts` 登录后从 `res.data.user.roles` 提取 `roleId`/`roleName` 写入 `user.roles`/`user.roleNames`。
- `user.ts` 增加 `roles`/`roleNames` 状态与 getter。
- `AccountOperator.vue` 用户卡片新增 `role: ${roleNames.join(', ')}` 展示；`workbranch/index.vue` 同步展示。
## 数据库设计
无数据库结构变更（复用登录返回的角色数据）。
## API设计
无新增或变更的 HTTP 接口（依赖登录接口已返回 `user.roles`）。
## 前端设计
- `core/core-frontend/src/modify/store/userInfo.ts`（CHG-FE-008）：登录成功后将 `res.data.user.roles` 映射写入 `user.roles`/`user.roleNames`（为空则置 `[]`）。
- `core/core-frontend/src/store/modules/user.ts`（CHG-FE-008）：`UserState` 增加 `roles`/`roleNames`，初始 `[]`；补充对应 getter。
- `core/core-frontend/src/layout/components/AccountOperator.vue`（CHG-FE-010）：新增 `roleNames` computed；用户卡片渲染 `role: ${roleNames.join(', ')}`。
- `core/core-frontend/src/views/workbranch/index.vue`：同步展示角色信息。
## 后端设计
无后端逻辑变更（角色数据由登录接口返回）。
## 实现记录
> 以下基于 `git show 9c2f0be0e`（commit message：工作台和右上角新增用户的角色信息，作者 lxj，2026-03-18）的真实改动：
- `userInfo.ts`：处理 `res.data.user.roles`，写入 `user.roles`/`user.roleNames`。
- `user.ts`：`roles`/`roleNames` 状态与 getter。
- `AccountOperator.vue`：新增 `roleNames` 并在用户卡片展示；`workbranch/index.vue` 同步。
## 测试与验收
- 用户卡片（右上角/工作台）：显示所属角色名称。
- 角色变更后：需重新登录才更新（符合缓存策略）。
- 回归：用户名/部门/岗位展示正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/modify/store/userInfo.ts`
