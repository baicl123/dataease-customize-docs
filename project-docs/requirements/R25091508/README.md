---
需求编号: R25091508
任务名称: 数据源拖拽需双方均为管理员
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/15 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
  - CHG-010
---
# R25091508 - 数据源拖拽需双方均为管理员
## 任务描述
来自腾讯文档：拖拽过去权限进行改变（数据源拖拽得双方都是管理员）。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
限制数据源树的拖拽（移动）操作：仅当拖拽方（被移动节点）与目标方（目标目录/节点）的当前用户均具备管理权限时，才允许拖拽并因此改变权限归属。拖拽开始时保存拖拽前树状态用于校验（约 1104–1120 行 `dragBeforeTreeState`），`handleDrop/allowDrop/handleDragStart` 由 `treeDraggble` 提供（约 1094 行），落库走 `DatasourceServer.move`（权限变更/失效逻辑见 R25091905）。
涉及模块：数据源前端树拖拽（`datasource/index.vue`）、数据源后端移动（`DatasourceServer` / `SysAuthDrShare`）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；拖拽状态与守卫，约 1094/1104–1120/1728 行）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；`move` 约 330 行、移动时权限失效/继承逻辑约 370–395 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`deleteAllDrAuth`/`selectAllPermList` 等）
---
## 数据库设计
无数据库结构变更（待核实；权限状态变更落于 `sys_auth_dr_share`）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：拖拽前保存树状态（`dragBeforeTreeState`），`allowDrop/handleDrop` 进行权限守卫（移动需双方管理权限），避免越权移动导致权限错乱。
---
## 后端设计
- `DatasourceServer.move`：移动时若 `pid` 变化，先 `deleteAllDrAuth(id, userId)` 失效其他用户权限，移动到根目录时按顶层文件夹权限做继承（约 370–395 行）；配合管理权限校验实现“双方管理员”约束。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：拖拽守卫（CHG-FE-006）。
- `DatasourceServer.java`：移动权限失效/继承（CHG-021a~e）。
- `SysAuthDrShareServiceImpl.java`：授权清理/查询（CHG-010）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
