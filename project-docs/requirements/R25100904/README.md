---
需求编号: R25100904
任务名称: 批量授权仅作用于勾选行修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/9 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
  - CHG-FE-002
---
# R25100904 - 批量授权仅作用于勾选行修复
## 任务描述
来自腾讯文档：数据源批量授权的时候，没有勾选的行也被更改了基础权限。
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
修复数据源权限批量授权范围错误：批量授权应**仅作用于用户勾选的行**，不应修改未勾选行的基础权限。
相关实现位于 `authDrShare.vue`（CHG-FE-001）+ `authDrShare.js`（CHG-FE-002）：
- 勾选状态：`el-table` 的 `@selection-change="handleSelectionChange"`（约 53 行）将勾选行写入 `ids.value`（约 3068–3070 行）；批量按钮 `:disabled="ids.length === 0"`（约 42 行）确保无勾选时不可发起批量。
- 批量确认 `confirmBatchConfig`（约 3859 行）以 `ids.value.map(user => {...})`（约 3887 行）构建待更新集合 `sysAuthDrShares`——**只取勾选行**；逐行携带 `authObjType` 并按类型映射正确的主键字段（`postId`/`deptId`/`userId`/`roleId`，约 3897–3905 行）。
- 调用 `updateBatchAllPerm({ dataResourceId, sysAuthDrShares })`（约 3908 行，接口定义见 `authDrShare.js` CHG-FE-002）提交，后端仅更新传入的勾选行。
实现方向：以勾选集合 `ids.value` 为唯一更新范围，并补全每行的 `authObjType` 与对应主键，避免未勾选行被波及、且避免按错误主键改到别的行。
涉及模块：数据源权限批量授权（前端 + 接口）。
接口设计：。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；`@selection-change` 约 53 行、`handleSelectionChange` 约 3068 行、`confirmBatchConfig` 约 3859 行、批量映射约 3887–3905 行、`updateBatchAllPerm` 调用约 3908 行）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；`updateBatchAllPerm` → `POST /system/authDrShare/updateBatchAllPerm` 约 88–93 行）
---
## 数据库设计
无数据库结构变更（待核实）；批量授权更新 `sys_auth_dr_share` 中传入的勾选行记录的基础权限字段。
---
## API设计
。
---
## 前端设计
- `authDrShare.vue`：批量授权以 `ids.value`（勾选行）为唯一更新范围，逐行携带 `authObjType` 与对应主键，确保未勾选行不被修改。
---
## 后端设计
- `updateBatchAllPerm` 接口：按前端传入的 `sysAuthDrShares`（仅勾选行）逐条更新基础权限，不影响未传入行。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`（CHG-FE-001）+ `authDrShare.js`（CHG-FE-002）：批量授权改为仅作用于勾选行 `ids.value`，并补全 `authObjType`/主键映射，修复未勾选行被改基础权限的问题。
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
