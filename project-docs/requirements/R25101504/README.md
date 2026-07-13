---
需求编号: R25101504
任务名称: 文件夹下的仪表板仍可授权（应受顶层权限管控）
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
  - CHG-SHARE-PANEL
  - CHG-009
---
# 文件夹下的仪表板仍可授权（应受顶层权限管控）
## 任务描述
文件夹下的仪表板还能授权。即位于文件夹（含子目录）之内的仪表板，仍出现"授权/分享"入口并可被授权，但其权限应以顶层文件夹为基准统一管控，不应逐层重复授权。
## 背景
仪表板/数据大屏与数据集同构，资源以"文件夹 + 叶子"的树形组织。授权（`share()`）应只在具备管理权限的**顶层资源**上操作；若子目录与叶子节点也都暴露授权入口，会导致权限被逐层拆分、与顶层策略不一致，管理混乱。
## 目标
对文件夹/子目录下的仪表板，授权入口应受顶层权限管控：仅顶层资源可授权；子目录/叶子节点不再提供可绕过顶层策略的授权入口，或对文件夹节点的授权以顶层资源 id 校验管理权限。
## 设计方案
复用与数据集同构的授权基础设施（`DeResourceTree.vue` 的 `share()`、`SysAuthShareService` 的 `getTopLevelResourceId` / `isManager`），将权限校验统一落在顶层资源上。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `share()`（约 773–797 行）：先 `getAuth(curCanvasType.value, id, 4)` 校验管理权限；对位于文件夹内的仪表板，应基于其顶层资源（`getTopLevelResourceId` 对应的 `pid==='0'` 节点）判断是否展示授权入口，避免在子目录/叶子节点上出现可绕过顶层策略的授权操作。
- 菜单定义（约 117–267 行 `folderMenuList` / 叶子菜单）：文件夹节点的"授权/分享"入口统一改为按顶层资源管控，子目录不再单独提供授权入口。
## 后端设计
- `core/core-backend/.../modify/service/impl/SysAuthShareService.java`：
  - `isManager(String resourceType, long resourceId, int authType)`（约 327 行）内部先 `getTopLevelResourceId(resourceType, resourceId)`（约 342 行），对 `dashboard`/`dataV` 类型向上回溯到顶层资源后再 `selectAuth`，保证"文件夹下的仪表板"按顶层权限判定管理权（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与现有 `DeResourceTree.share()` + `SysAuthShareService.getTopLevelResourceId/isManager`（dashboard/dataV 分支）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板分享/授权 → CHG-SHARE-PANEL；后端顶层权限校验 → CHG-009。
## 测试与验收
- 在文件夹内新建仪表板，确认其授权入口受顶层文件夹权限管控（仅顶层可授权，子目录节点不暴露独立授权入口）。
- 对顶层文件夹授权后，其下仪表板继承顶层策略，不被重复拆分授权。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（share 函数）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getTopLevelResourceId / isManager）
