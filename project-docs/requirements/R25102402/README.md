---
需求编号: R25102402
任务名称: 数据源列权限配置表名旁按钮无效
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 3
登记人: 罗春
登记日期: 2025-10-24
开发跟进人: 刘兴娟
测试跟进人: 罗春
投产日期: 2025-10-29
commit-id:
  - 056a2786
updated: 2026-07-10
---
# R25102402 - 数据源列权限配置表名旁按钮无效
## 任务描述
数据源的列权限配置处的表名旁边的按钮无效。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25102402；登记人 罗春，登记日期 2025-10-24，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般），分类 bug。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据源列权限配置界面中，表名旁边的按钮（如打开表规则/列权限弹窗）点击无响应，用户无法配置表级/列级规则。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据源列权限配置处，表名旁的按钮应可正常打开对应配置弹窗。）
---
## 设计方案
总体设计：前端修复 `authDrShare.vue` 中表名旁按钮的点击处理（具体 handler 待据正确 commit 确认）。
经 (3.4) 源码核实，数据源列权限配置 UI 位于 `core/core-frontend/src/components/modify/authDrShare.vue`（4120 行），相关交互点：
- 表名输入：`includeTables` / `excludeTables` 的 `el-input` 带 `@click="openTableRuleDialog(scope.row, 'includeTables'|'excludeTables')"`，点击打开表规则弹窗（即"表名旁按钮"最可能的所指）。
- 列权限按钮：每行的 `el-button @click="openColumnPermissionDialog(scope.row)"`（第 105–111 行），打开列权限配置弹窗。
- 批量配置：`openBatchTableRuleDialog` / `openBatchColumnConfig`（第 194、208 行）。
"表名旁按钮无效"最可能涉及上述某个 click handler 在修复前的失效（如事件未绑定、弹窗未渲染、或条件禁用）。因关联 commit 在仓库中缺失，无法定位确切修复点与 diff。
涉及模块：数据源权限模块（前端 `authDrShare.vue`）。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`authDrShare.vue`（前端）
---
## 数据库设计
无数据库修改（纯前端交互修复）。
---
## API设计
数据源列权限/表规则相关接口（`authDrShare.js` / `batchAuthShare.js`）未涉及本次修复的接口签名变更；按钮失效属前端事件绑定/弹窗渲染问题。详细接口见 [api.md](api.md)。
---
## 前端设计
页面变化：修复表名旁按钮的点击交互（具体为 `openTableRuleDialog` / `openColumnPermissionDialog` 之一）。
权限控制：无变更（沿用既有数据源列权限鉴权）。
---
## 后端设计
无后端代码改动（本需求为前端交互 bug）。
---
## 实现记录
commit `056a2786`：**经 `git cat-file -t` 核查，该对象在本地代码仓中不存在**（`fatal: Not a valid object name 056a2786`），疑似哈希记录有误或来自未拉取分支。3.1 验证失败，无法获取实际 diff。
源码核实（3.4）：当前 `authDrShare.vue` 中表名旁按钮（`openTableRuleDialog` / `openColumnPermissionDialog`）的事件绑定已存在且看似完整，但无法确认哪一版修复了"无效"问题（缺 commit 实证）。
关联变更（已投产）：
- 数据源列权限/分享相关 Change 主要为 CHG-021a-e（数据源模块）、CHG-010（`SysAuthDrShareController` 对应前端 `authDrShare.vue` 的分享逻辑）。
- 因无可用 commit 实证，无法做文件级硬匹配，故**不臆造关联 Change**，列为**待人工据正确 commit 确认**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
