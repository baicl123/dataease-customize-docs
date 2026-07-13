---
需求编号: R25091506
任务名称: 文件夹新增描述字段
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/15 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-021d
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021e
  - CHG-FE-006
---
# R25091506 - 文件夹新增描述字段
## 任务描述
来自腾讯文档：文件夹添加描述。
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
为数据源树中的“文件夹”节点增加描述（description）字段：后端在 `CoreDatasource` 实体扩展 `description` 属性并在保存/新建文件夹时持久化；前端在文件夹表单/树节点展示该描述。
涉及模块：数据源后端实体（`CoreDatasource`）、数据源后端保存（`DatasourceServer`）、数据源前端树/表单（`datasource/index.vue`）。
接口设计：见 [api.md](api.md)（本需求无新增接口，复用文件夹保存接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/dao/auto/entity/CoreDatasource.java`（CHG-021d；新增 `private String description;` 及 getter/setter，约 35/123/126–127 行）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；文件夹保存/新建携带 description）
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；文件夹对象含 `description` 约 558 行，保存/新建请求携带 `description`（如 861/872 “文件夹描述”、918/935/1049/1068/1140/1156 行））
---
## 数据库设计
`core_datasource` 表新增 `description` 列（varchar，可空），用于存储文件夹描述（CHG-021d 相关实体扩展）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：文件夹表单新增“描述”输入并随保存/新建请求提交；树节点详情展示 `description`（默认“暂无描述”）。
---
## 后端设计
- `CoreDatasource` 实体扩展 `description` 字段（CHG-021d）。
- `DatasourceServer`：文件夹保存/新建将 `description` 一并持久化（CHG-021a~e）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `CoreDatasource.java`：`description` 字段（CHG-021d）。
- `DatasourceServer.java`：文件夹保存携带 description（CHG-021a~e）。
- `datasource/index.vue`：文件夹描述 UI 与提交（CHG-FE-006）。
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
