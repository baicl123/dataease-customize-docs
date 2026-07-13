---
需求编号: R25042401
任务名称: 新建文件夹后列表未刷新显示
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2025/4/24 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: ""
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R25042401 - 新建文件夹后列表未刷新显示
## 任务描述
来自腾讯文档：新建了文件夹之后显示新建成功，但实际在列表中没有看到那个文件夹。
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
新建数据源/文件夹后在左侧树与列表刷新逻辑修复：保存成功后显式刷新数据源树/列表，确保新文件夹节点出现并展开。
涉及模块：数据源前端树/列表（`datasource/index.vue`）、数据源后端保存（`DatasourceServer`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e，文件夹保存时插入管理权限 `log.info/error` 见 495/498 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：新建文件夹成功后触发树/列表刷新，确保节点可见。
- 权限：文件夹创建后由后端插入管理权限（仅创建人可管理）。
---
## 后端设计
- `DatasourceServer`：文件夹保存流程在 495/498 行对“插入管理权限”有 `log.info/error` 记录，属同源代码路径。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：数据源树/列表渲染与刷新（CHG-FE-006）。
- `DatasourceServer.java`：文件夹保存与权限插入（CHG-021a~e）。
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
