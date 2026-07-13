---
需求编号: R25092505
任务名称: 文件夹节点顶部名称左侧加文件夹图标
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
  - CHG-FE-006
---
# R25092505 - 文件夹节点顶部名称左侧加文件夹图标
## 任务描述
来自腾讯文档：点击文件夹，右侧顶部文件名名称的左边加上文件夹的图标。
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
选中文件夹节点后，右侧详情区顶部（`.datasource-info` → `.info-method`，约 2085–2094 行）在名称 `nodeInfo.name`（约 2092–2093 行）左侧展示一个图标（`Icon :static-content="getDsIconType(nodeInfo.type)"`，约 2088 行）。由于 `nodeInfo.type === 'folder'` 时 `getDsIconType` 返回文件夹类型图标，故文件夹节点顶部名称左侧已带文件夹图标，与数据源节点带数据源图标保持一致。
涉及模块：数据源详情区顶部（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；顶部 `.info-method` 图标 `getDsIconType(nodeInfo.type)` 约 2088 行、名称 `nodeInfo.name` 约 2092–2093 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：文件夹节点右侧顶部名称左侧展示文件夹图标（通过 `getDsIconType(nodeInfo.type)` 按节点类型返回对应图标）。
---
## 后端设计
无后端改动（待核实，纯前端图标展示）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：文件夹节点顶部名称左侧图标展示（CHG-FE-006）。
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
