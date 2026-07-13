---
需求编号: R251124001
任务名称: 无菜单权限时导航栏区域显示（404 路由化）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/24 9:42
开发跟进人: 董婉晴
测试跟进人: 罗春
投产日期: 2026年1月8日
commit-id:
  - 630fc30e4
updated: 2026-07-13
关联Change:
  - CHG-FE-010
  - CHG-FE-008
---
# R251124001 - 无菜单权限时导航栏区域显示（404 路由化）
## 任务描述
用户没有 DataEase 的菜单权限时，导航栏区域显示异常（原 404 为独立页面，导致无权限用户看到不完整/异常的导航区域）。
## 背景
原 404 页面作为独立路由存在，不处于主布局（`layout`）内，导致无菜单权限的用户访问时导航栏（导出按钮等）显示异常。需将 404 作为主布局子路由，统一导航区域行为。
## 目标
将 404 页面挂到主布局下作为子路由，并对无权限场景下的导出等导航元素按 `meta` 标志控制显隐。
## 设计方案
- `router/index.ts`：新增 `/404` 路由，作为 `layout/index.vue` 的子路由，内嵌 `views/404/index.vue`，`meta` 设 `hideSidebar/hideMenu/hideExport`。
- `Header.vue`：导出中心入口按钮增加 `v-if="!$route.meta.hideExport"`。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
- `core/core-frontend/src/router/index.ts`（CHG-FE-008）：`routes` 数组追加 `/404` → `layout/index.vue` 子路由，包含 `NotFound` 子路由，`meta: { hideSidebar, hideMenu, hideExport: true }`。
- `core/core-frontend/src/layout/components/Header.vue`（CHG-FE-010）：导出中心 `el-tooltip` 外包 `v-if="!$route.meta.hideExport"`。
## 后端设计
无后端逻辑变更（commit 含 `core/core-backend/doc/dwq.md` 提交说明文档，非运行时代码）。
## 实现记录
> 以下基于 `git show 630fc30e4`（commit message：`用户没有dataease的菜单权限时，导航栏区域显示`，作者 dwq，2025-11-26）的真实改动：
- `router/index.ts`：新增 `/404` 路由（layout 子路由 + NotFound 子路由 + meta 隐藏标志）。
- `Header.vue`：导出按钮增加 `v-if="!$route.meta.hideExport"`，避免无权限场景下错误展示导出入口。
## 测试与验收
- 无 DataEase 菜单权限的用户：导航栏区域显示正常（404 处于主布局内，导出按钮按 meta 隐藏）。
- 有权限用户：导航栏与导出入口正常显示。
- 回归：404 页面可正常访问，不影响其他路由。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/router/index.ts`
