---
需求编号: R25092901
任务名称: 优化查看权限文件夹内新建提示信息
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/9/29 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
  - CHG-FE-004
---
# R25092901 - 优化查看权限文件夹内新建提示信息
## 任务描述
来自腾讯文档：更改在只有查看权限文件夹内新建的提示信息。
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
在“只有查看权限”的文件夹内点击新建（数据源/文件夹）时，原提示信息表述不准确或不友好，本需求将其改为更清晰的提示（如明确告知“无新建权限”或“该文件夹为只读”）。
新建入口与提示位于：
- `datasource/index.vue`：数据源新建按钮 `v-hasPerm="['datasourceCreate']"`（约 2076 行），树节点“新建文件夹”选项按权限条件返回（约 212、235 行注释“只有当用户有文件夹创建权限时…才返回新建文件夹选项”）；无权限时提示逻辑。
- `DeResourceGroupOpt.vue`（CHG-FE-004）：新建/保存时的权限校验与提示。
修复方向：统一将“查看权限文件夹内新建”的提示文案调整为准确、友好的表述。
涉及模块：数据源新建入口与提示（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；新建按钮权限 `v-hasPerm="['datasourceCreate']"` 约 2076 行、新建文件夹权限判断约 212/235 行）
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004；新建保存提示）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue` / `DeResourceGroupOpt.vue`：查看权限文件夹内新建时，提示文案调整为准确、友好的表述。
---
## 后端设计
无后端改动（待核实，纯前端提示文案调整）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue` + `DeResourceGroupOpt.vue`：查看权限文件夹内新建提示信息优化（CHG-FE-006 / CHG-FE-004）。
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
