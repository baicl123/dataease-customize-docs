---
需求编号: R25092510
任务名称: 修复复制数据源被识别为文件夹
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/9/25 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
  - CHG-FE-004
---
# R25092510 - 修复复制数据源被识别为文件夹
## 任务描述
来自腾讯文档：复制时将数据源识别为文件夹了。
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
复制数据源时，应作为“数据源（叶子节点）”复制，而非“文件夹”。问题表现为复制流程把数据源误判为文件夹（`type` 取 `folder` 语义），导致复制出的节点类型错误。
复制由资源树通用对话框 `DeResourceGroupOpt.vue` 承载：`copy` 命令下 `resourceForm.name = data.name + '_copy'`（约 194 行），并通过 `nodeType`（约 41、146 行）与 `optSource`（约 147 行，`data.leaf || type === 'leaf' ? sourceLabel : t('visualization.folder')`）决定节点类型语义；`datasource/index.vue` 的 `handleCopy`（约 1124 行）设置 `datasource.copy = true`（约 1171 行）并打开数据源编辑器。修复方向为：复制数据源时正确保持 `leaf`/`type` 为数据源语义（非 folder），使复制产物类型正确。
涉及模块：资源树复制对话框（前端）、数据源复制处理（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004；copy 命令 `resourceForm.name` 约 194 行、`nodeType`/`optSource` 约 41/146/147 行、复制路由约 301/336 行）
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`handleCopy` 约 1124 行、`datasource.copy = true` 约 1171 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `DeResourceGroupOpt.vue` / `datasource/index.vue`：复制数据源时保持数据源（叶子）类型语义，避免被识别为文件夹。
---
## 后端设计
无后端改动（待核实，纯前端复制类型判断）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DeResourceGroupOpt.vue` + `datasource/index.vue`：复制数据源类型语义修正（CHG-FE-004 / CHG-FE-006）。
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
