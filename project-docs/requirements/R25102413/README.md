---
需求编号: R25102413
任务名称: 删除弹窗无授权提示优化
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/24 17:03
开发跟进人: 刘兴娟
测试跟进人: 罗春
投产日期: 2026年1月22日
commit-id:
  - 39afcb0c
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-FE-005
  - CHG-FE-006
---
# R25102413 - 删除弹窗无授权提示优化
## 任务描述
当资源或者根目录没有授权给别人，即只有当前用户有管理权限时，点击删除按钮出现的弹窗中无需提示"已授权给一个用户"，否则会造成误解。
## 背景
删除文件夹/资源前的确认弹窗会统计 `authStats.authCount`（已授权用户数）。旧逻辑只要 `authCount > 0` 就提示"已授权给 N 个用户/影响子资源"，但"只有当前用户自己"这种场景（adminCount 仅含自己）也被计入，导致弹窗凭空出现误导性的授权提示。
## 目标
仅在"除当前用户外确实授权给他人"时才展示授权提示，避免单管理员场景下的误导提示。
## 设计方案
将删除确认弹窗中授权提示的判定条件由 `authCount > 0` 收紧为 `authCount > 1`（排除仅当前用户自身这 1 个授权记录）。涉及共享树 `DeResourceTree.vue` 的删除确认逻辑，以及数据集/数据源树中的同类提示文案清理。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`（CHG-FE-004）：`operation()` 删除确认弹窗三处判定 `authStats.authCount > 0` 统一改为 `> 1`，并补充注释"排除只有当前用户的情况"；同时对 `proxyAllowDrop` 中多余空行做清理。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）、`datasource/index.vue`（CHG-FE-006）：对 `handleNodeClick` 等处的空行/空格做格式清理（非功能改动）。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show 39afcb0c`（commit message：`修复文件夹提示信息`，作者 liuxingjuan，2025-10-28）的真实改动：
- `DeResourceTree.vue` 删除确认弹窗：
  - 第 467 行附近：授权统计提示由 `if (authStats.authCount > 0)` 改为 `if (authStats.authCount > 1)`。
  - 第 537、555 行附近：文件夹授权警告与影响提示同样由 `> 0` 改为 `> 1`，并在影响提示处去掉"有授权用户或子项目"的 OR 条件，仅保留 `authCount > 1`。
- `dataset/index.vue` / `datasource/index.vue`：仅空白字符清理（`barInfoApi` 回调与 `Object.assign(nodeInfo, …)` 处的多余空行移除），无逻辑变化。
## 测试与验收
- 单管理员（仅自己有管理权限）删除资源/文件夹：确认弹窗不再出现"已授权给用户"提示。
- 确实授权给他人（authCount > 1）时：提示仍正常展示。
- 回归：数据集/数据源/仪表板/数据大屏删除确认弹窗文案与交互不变。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`
