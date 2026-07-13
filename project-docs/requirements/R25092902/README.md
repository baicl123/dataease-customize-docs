---
需求编号: R25092902
任务名称: 无权限新建前置拦截
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 用户交互逻辑变更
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
# R25092902 - 无权限新建前置拦截
## 任务描述
来自腾讯文档：没有权限新建时，该用户应看不到加号或者在点击新建时就提示没有权限，而不是在保存的时候才提示。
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
将“新建”权限校验从“保存时后端拦截”提前到“入口处前端前置拦截”：无 `datasourceCreate` / `datasourceCreateFolder` 权限的用户，在数据源列表不再看到新建按钮/加号，或在点击新建即给出无权限提示，避免在填写保存后才被告知无权限的较差体验。
前端入口与权限判断位于：
- `datasource/index.vue`（CHG-FE-006）：
  - 空状态新建按钮 `v-hasPerm="['datasourceCreate']"`（约 2076 行）——无权限时按钮直接不渲染。
  - 树节点右键菜单：基于 `permissions` 计算 `hasCreatePerm`/`hasFolderCreatePerm`（约 206、207 行），仅当包含 `datasourceCreate` / `datasourceCreateFolder`（或 `*:*:*`）时才返回“新建数据源”/“新建文件夹”菜单项（约 213、227、236 行）。
- `DeResourceGroupOpt.vue`（CHG-FE-004）：新建/重命名/移动等操作的保存入口与提示。
实现方向：以 `v-hasPerm` 指令 + 菜单项权限前置过滤，替代“先允许打开再在保存时由后端报错”的旧逻辑。
涉及模块：数据源新建入口权限前置校验（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口，沿用既有新建/保存接口，仅前端入口可见性变化）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`v-hasPerm="['datasourceCreate']"` 约 2076 行、菜单权限判断 `hasCreatePerm`/`hasFolderCreatePerm` 约 206–207/213/227/236 行）
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004；新建保存入口与提示）
---
## 数据库设计
无数据库结构变更（待核实，纯前端权限入口控制）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：新建按钮 `v-hasPerm="['datasourceCreate']"`（无权限不渲染）；树右键菜单按 `hasCreatePerm`/`hasFolderCreatePerm` 过滤“新建数据源/新建文件夹”项，无权限不展示入口。
- `DeResourceGroupOpt.vue`：新建/保存交互前置提示无权限。
---
## 后端设计
无后端逻辑改动（待核实；权限判定仍由后端接口兜底，前端仅做入口可见性优化）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue` + `DeResourceGroupOpt.vue`：新建权限前端前置拦截，无权限时隐藏入口/提前提示（CHG-FE-006 / CHG-FE-004）。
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
