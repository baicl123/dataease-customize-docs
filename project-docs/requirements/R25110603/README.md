---
需求编号: R25110603
任务名称: 资源权限调整（链接分享须管理权限）
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
  - 仪表板
  - 数据大屏
任务分类: 合规性与审计
优先级: 3
登记人: 白春礼
登记日期: 2025-11-06
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - ebc9d1c8
  - d0179c5f
投产日期: 2026-01-22
updated: 2026-07-10
关联Change:
  - CHG-FE-003
---
# R25110603 - 资源权限调整（链接分享须管理权限）
## 任务描述
权限调整：
1、对资源有管理权限时，才可以通过链接分享仪表板和大屏。
2、所有权和管理权分离：创建人应该只有编辑（含删除）权限，不能授权和分享。
3、增加业务管理员角色，用于授权。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25110603；登记人 白春礼，登记日期 2025-11-06，投产日期 2026-01-22。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：合规要求——分享等高风险操作须收敛到管理权限；明确所有权与管理权分离，并引入业务管理员角色。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
总体设计：在链接分享弹窗打开入口 `ShareVisualHead.vue` 的 `openPopover` 中新增管理权限校验，无管理权限（authDetails=4）时拦截并提示。
涉及模块：分享面板 `ShareVisualHead.vue`。
为什么这样设计：在分享弹窗打开这一关键动作上做权限闸门，满足"有管理权限才可链接分享"的合规要求。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`ShareVisualHead.vue`（前端分享面板）
---
## 数据库设计
无数据库变更（本 commit 范围内）。
---
## API设计
无新增接口；复用前端权限查询 `getAuth(resourceType, resourceId, authDetails)`。。
---
## 前端设计
页面变化：`openPopover` 改为 `async`，打开分享设置前 `await getAuth(props.resourceType, props.resourceId, 4)`，返回非真则 `ElMessage.error('没有管理权限，无法打开分享设置')` 并 return。
权限控制：链接分享入口新增"管理权限"前置校验（authDetails=4）。
---
## 后端设计
无后端代码改动（本 commit 范围内）。
---
## 实现记录
commit `ebc9d1c8`（Author: czl(陈泽林)，2026-01-07，说明「对资源有管理权限时，才可以通过链接分享仪表板和大屏」）**已验证存在于代码仓**；其改动覆盖需求描述第 1 点。
commit `d0179c5f`（CSV 记录的另一 commit）**仓中不存在**（`git cat-file` 报 Not a valid object name），无法核验其改动；需求描述第 2、3 点（所有权/管理权分离、业务管理员角色）可能落在该缺失 commit 或后续提交中，待补充核实。
改动文件（commit `ebc9d1c8`，+10/-1）：
- `core/core-frontend/src/views/share/share/ShareVisualHead.vue`：`openPopover` 增加 `getAuth(...,4)` 管理权限校验。
关联变更（已投产）：
- `ShareVisualHead.vue` → **CHG-FE-003**（`frontend-share` · 分享面板）
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 刘兴娟）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
