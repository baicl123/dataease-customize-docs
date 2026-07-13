---
需求编号: R25101509
任务名称: 子目录不应显示授权按钮且权限须按顶层校验
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-SHARE-PANEL
---
# 子目录不应显示授权按钮且权限须按顶层校验
## 任务描述
子目录也显示了"授权"按钮，需要删除；并且对子目录和文件夹下的仪表板，权限不是根据顶层来校验的（应按顶层资源统一校验）。
## 背景
与 R25101504 同类：授权入口若出现在子目录节点，会破坏"顶层文件夹统一管控"的权限模型；同时权限判定若直接以当前节点 `id` 查询而非回溯到顶层资源 `id`，会导致子目录/文件夹下仪表板的可见性、编辑、管理判断与顶层策略脱节。
## 目标
1. 移除子目录节点的"授权"入口；
2. 子目录及文件夹下的仪表板，其权限（可见/编辑/管理）一律按顶层资源校验。
## 设计方案
复用数据集同构的顶层权限回溯：`SysAuthShareService.getTopLevelResourceId(resourceType, resourceId)` 向上回溯到 `pid==='0'` 的顶层节点，`isManager`/`isCreator`/`getAuth` 均以顶层 `id` 判定。前端菜单对子目录节点隐藏授权入口。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 菜单定义（约 117–267 行）：子目录节点（`nodeType==='folder'` 且非顶层）不再提供"授权/分享"入口。
- `share()`（约 773–797 行）：对文件夹/子目录下的仪表板，以顶层资源 id 校验管理权限（4），避免逐节点授权。
## 后端设计
- `core/core-backend/.../modify/service/impl/SysAuthShareService.java`：
  - `getTopLevelResourceId(String resourceType, Long resourceId)`（约 342 行）：对 `dataV`/`dashboard` 类型向上回溯至顶层资源 id。
  - `isManager(String resourceType, long resourceId, int authType)`（约 327 行）：先取 `topResourceId = getTopLevelResourceId(...)`，再 `selectAuth(resourceType, userId, topResourceId, authType)`，保证子目录/文件夹下的仪表板按顶层权限判定（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `SysAuthShareService.getTopLevelResourceId/isManager`（dashboard/dataV 分支）及 `DeResourceTree` 菜单核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端顶层权限 → CHG-009；前端分享入口 → CHG-SHARE-PANEL。
## 测试与验收
- 进入多层文件夹下的仪表板，确认子目录节点无"授权"按钮。
- 对顶层文件夹授权/取消，其下所有子目录与仪表板的可见性、编辑、管理随顶层策略变化。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getTopLevelResourceId / isManager）
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（share / 菜单）
