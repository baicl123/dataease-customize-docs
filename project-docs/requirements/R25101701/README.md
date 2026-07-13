---
需求编号: R25101701
任务名称: 文件夹新建权限提示文案修正
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: 可用性优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-17
开发跟进人: 刘兴娟
测试跟进人: 
commit-id:
  - 9cf3bd27
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-004
---
# R25101701 - 文件夹新建权限提示文案修正
## 任务描述
在只有查看权限的文件夹下新建，提示"没有管理权限"，应该是"没有管理或编辑权限"。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101701；登记人 罗春，登记日期 2025-10-17，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：在仅拥有查看权限的文件夹下点击新建，前端误报"没有管理权限"，而实际缺的是管理或编辑权限，文案不准确造成误解。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：将新建/操作场景下的权限不足提示统一为"没有管理或编辑权限"，与后端鉴权语义一致。）
---
## 设计方案
总体设计：在前端资源树 `DeResourceTree.vue` 的新建操作分支 `addOperation` 中，将无权限提示文案由 `没有管理权限` 修正为 `没有管理或编辑权限`，与既有 `isCreator(curCanvasType, id)` 鉴权结果（仅校验创建者/管理权限）对齐，避免用户误以为"缺管理权限"。
涉及模块：资源树公共组件（`core/core-frontend/src/views/common/DeResourceTree.vue`）。
为什么这样设计：仅作前端提示文案修正，不改动鉴权逻辑，风险最低。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DeResourceTree.vue`（前端公共视图，非核心类侵入）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口；改动仅影响前端 `ElMessage.error` 文案。相关既有接口。
---
## 前端设计
页面变化：`DeResourceTree.vue` 的 `addOperation` 中，当 `isCreator` 返回无权限时，提示由 `没有管理权限` 改为 `没有管理或编辑权限`。
权限控制：沿用既有 `isCreator(curCanvasType.value, Number(data.id))` 校验，无新增权限点。
菜单调整：无。
按钮控制：无新增。
---
## 后端设计
无后端代码改动（纯前端文案修正）。
---
## 实现记录
commit `9cf3bd27`（Author: liuxingjuan，日期 2025-10-17，说明「数据集仪表板新建文件夹提示信息修改」）**已验证存在于代码仓**。
> 数据质量附记：CSV 中 R25101701 行未记录 commit-id；该 commit 由源码分析（commit 改动与需求描述一致）反查得到，并与 R25101524 共享同一 commit。
改动文件（同一 commit 跨多文件，本需求覆盖资源树部分）：
- `core/core-frontend/src/views/common/DeResourceTree.vue`（+8/-8，含本需求相关 hunk）：
  - `addOperation`：无权限提示 `ElMessage.error('没有管理权限')` → `ElMessage.error('没有管理或编辑权限')`。
关联变更（已投产）：
- `DeResourceTree.vue` → **CHG-FE-004**（`frontend-views` · 资源树公共视图）→ **硬匹配（commit 实证）**。
- 注：同一 commit 还改动了 `dataset/index.vue`（数据集新建提示），归属 R25101524（CHG-FE-005）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
