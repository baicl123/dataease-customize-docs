---
需求编号: R25092501
任务名称: 目录授权去掉标题旁的提示信息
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
  - CHG-FE-002
---
# R25092501 - 目录授权去掉标题旁的提示信息
## 任务描述
来自腾讯文档：目录的授权，去掉标题旁边的提示信息。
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
数据源授权对话框 `authDrShare.vue`（含“目录授权”场景）的标题区原本带有一个提示图标（`el-tooltip`，约 7–14 行），悬浮展示 `t('modify.html')` 的说明文案（include/exclude 表规则正则说明）。对于“目录授权”场景，该提示信息无实际意义，因此修复为仅在数据源（`isDatasource`）授权时展示该标题提示，目录授权时不再显示。
当前代码已体现该修复：标题提示 `el-tooltip` 带 `v-if="isDatasource"`（约 7 行），目录授权（`isDatasource === false`）时隐藏。
涉及模块：数据源/目录授权对话框（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；标题区 `el-tooltip` 提示约 7–14 行，带 `v-if="isDatasource"`）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；授权接口，本需求无接口变更）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：标题旁提示图标（`el-tooltip`）加 `v-if="isDatasource"`，目录授权（`isDatasource` 为 false）时不再展示该提示信息。
---
## 后端设计
无后端改动（待核实，纯前端对话框提示显隐调整）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：目录授权标题提示按 `isDatasource` 显隐（CHG-FE-001）。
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
