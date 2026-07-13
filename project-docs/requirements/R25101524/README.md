---
需求编号: R25101524
任务名称: 新建文件夹权限提示信息修改
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 数据集
  - 仪表板
任务分类: 日志优化
优先级: 3
登记人: 董婉晴
登记日期: 2025-10-15
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 9cf3bd27
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-004
  - CHG-FE-005
---
# R25101524 - 新建文件夹权限提示信息修改
## 任务描述
新增文件夹成功或失败，日志都没显示。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101524；登记人 董婉晴，登记日期 2025-10-15，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：新建文件夹相关提示/日志信息不准确或不显示。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：新建文件夹的成功/失败提示与日志应正确显示。）
---
## 设计方案
总体设计：前端权限提示文案修正。commit `9cf3bd27`（「数据集仪表板新建文件夹提示信息修改」）在两处"新建文件夹"权限校验的 `ElMessage.error` 文案由 `没有管理权限` 改为 `没有管理或编辑权限`，使无权限提示更准确（涵盖"编辑"权限）。
涉及改动文件：
- `DeResourceTree.vue`（`addOperation` 中 `isCreator` 校验失败提示）。
- `dataset/index.vue`（`addOperation` 中 `isCreator("dataset", ...)` 校验失败提示）。
> (3.4) 源码核实说明：腾讯文档描述聚焦"日志没显示"，而 commit 实际改动为**权限提示文案**（"没有管理权限"→"没有管理或编辑权限"），二者口径略有出入；按"源码即真理"记录实际改动，需求描述与 commit 的偏差待向开发（刘兴娟）核实。
涉及模块：资源树/数据集前端（`frontend-views` / `frontend-visualization`）。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`DeResourceTree.vue`、`dataset/index.vue`
---
## 数据库设计
无数据库修改（纯前端文案）。
---
## API设计
无后端接口变更（前端仅调整 `ElMessage.error` 文案）。详细见 [api.md](api.md)。
---
## 前端设计
页面变化：新建文件夹时无权限提示文案变更。
- `DeResourceTree.vue` `addOperation`：`ElMessage.error('没有管理权限')` → `ElMessage.error('没有管理或编辑权限')`。
- `dataset/index.vue` `addOperation`：同上。
权限控制：无新增；复用既有 `isCreator` 权限校验。
---
## 后端设计
无后端代码改动。
---
## 实现记录
commit `9cf3bd27`（Author: liuxingjuan，日期 2025-10-17，说明「数据集仪表板新建文件夹提示信息修改」）**已验证存在于代码仓**。
改动文件（2 个，+8/-8）：
- `core/core-frontend/src/views/common/DeResourceTree.vue`：`addOperation` 内权限提示文案修改。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：同上。
关键代码（dataset/index.vue）：
```ts
const flag = await isCreator("dataset", data.id)
if (!flag.data) {
  ElMessage.error('没有管理或编辑权限')   // 原为 '没有管理权限'
  return;
}
```
关联变更（已投产）：
- `DeResourceTree.vue` → **CHG-FE-004**（frontend-views · 资源树/工具栏/工作台授权门控）→ 硬匹配。
- `dataset/index.vue` → **CHG-FE-005**（frontend-visualization · 数据集授权分享集成）→ 硬匹配。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 董婉晴）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
