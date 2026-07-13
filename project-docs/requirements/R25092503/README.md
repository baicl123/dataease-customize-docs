---
需求编号: R25092503
任务名称: 优化权限管理弹窗 include/exclude 显示稳定性
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/25 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R25092503 - 优化权限管理弹窗 include/exclude 显示稳定性
## 任务描述
来自腾讯文档：数据源的权限管理弹窗不稳定，include 和 exclude 有时候要等待两三秒才显示。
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
数据源授权对话框 `authDrShare.vue` 的权限列表（约 53 行 `el-table v-loading="loading"`）中包含 `include`（约 80 行）与 `exclude`（约 93 行）两列，二者均带 `v-if="isDatasource"` 且仅当数据源有效、存在表列表时才渲染。问题表现为打开弹窗后 include/exclude 列需等待 2–3 秒才出现（与表清单异步加载、整体 `loading` 状态、列渲染时机有关）。
修复方向（基于源码现状推断）：稳定 include/exclude 列的显示——在表清单加载完成、`loading` 置否后再渲染列；或优化表格 `loading` 粒度，使 include/exclude 列随数据就绪即时展示，避免“先空白后延迟出现”的观感。当前代码 include/exclude 列已与 `isDatasource` 及表列表存在绑定，显示稳定性依赖 `loading` 状态与 `permList` 数据就绪时机。
涉及模块：数据源授权对话框（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；权限列表 `v-loading="loading"` 约 53 行、include 列约 80 行、exclude 列约 93 行、表规则加载相关逻辑）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：稳定 include/exclude 列渲染，使其随表清单加载完成即时显示，消除打开弹窗后延迟 2–3 秒才出现的观感。
---
## 后端设计
无后端改动（待核实，纯前端显示稳定性优化）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：include/exclude 列显示稳定性优化（CHG-FE-001）。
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
