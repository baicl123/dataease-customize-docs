---
需求编号: R251121001
任务名称: 前端权限缓存导致切换用户权限错乱修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 白春礼
登记日期: 2025/11/21 14:17
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2026年1月8日
commit-id:
  - 758e61fc
updated: 2026-07-13
关联Change:
  - CHG-FE-016
  - CHG-FE-008
---
# R251121001 - 前端权限缓存导致切换用户权限错乱修复
## 任务描述
权限问题：查询角色可以创建仪表板、大屏。问题分析：当登录过有权限的账号后，再切换为无权限的用户，会出现该问题。原因是由于前端缓存导致。解决方案：登录时清理前端缓存。
## 背景
`v-hasPerm` 指令在 `mounted` 时一次性根据当时 `userInfoStore().permissions` 决定元素显隐（无权限则 `removeChild`）。切换用户后，`permissions` 变化但已挂载指令不会重新计算，导致旧权限用户的菜单/按钮仍残留显示。
## 目标
使 `v-hasPerm` 指令在 `permissions` 变化时实时重算元素显隐，并在登录时清理缓存，避免切换用户后权限错乱。
## 设计方案
- 重写 `Permission/index.ts` 的 `v-hasPerm` 指令：`mounted` 时应用显隐并 `watch(store.permissions)` 实时更新；`updated` 时重算；`unmounted` 时停止 watch。
- `logout.ts` 配合在登录/登出时清理前端缓存。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
- `core/core-frontend/src/modify/directive/Permission/index.ts`（CHG-FE-016）：
  - 新增 `evalVisible(flag, permissions)` 与 `applyVisibility(el, visible)`（通过 `el.style.display` 控制，保留原 display）。
  - `mounted`：应用显隐并 `watch(() => store.permissions, …)` 实时更新；`updated` 重算；`unmounted` 停止 watch。
  - `vertifyAuth` 改为数组安全判断。
- `core/core-frontend/src/utils/logout.ts`（CHG-FE-008）：登录相关清理逻辑配合（缓存清除）。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show 758e61fc`（commit message：`修复前端权限缓存问题`，作者 czl，2025-11-21）的真实改动：
- `Permission/index.ts`：由"mounted 时一次性 removeChild"改为"mounted 应用显隐 + watch permissions 动态显隐 + updated/unmounted 处理"，彻底解决切换用户后权限不刷新。
- `logout.ts`：增加登录时清理缓存的配套处理。
## 测试与验收
- 用例：用有"创建仪表板/大屏"权限的账号登录 → 切到无权限账号 → 确认相关菜单/按钮不再显示（无权限用户无法创建仪表板/大屏）。
- 回归：正常权限用户在各自权限下菜单/按钮显示正确。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/modify/directive/Permission/index.ts`
