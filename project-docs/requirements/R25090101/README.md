---
需求编号: R25090101
任务名称: 数据源保存名称取消重名校验
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 可用性优化
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/1 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R25090101 - 数据源保存名称取消重名校验
## 任务描述
来自腾讯文档：数据源保存名称时取消重名校验。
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
数据源保存（新建/更新）时不再做名称重复校验：将保存路径中的 `dataSourceManage.checkName(dataSourceDTO)` 调用注释掉，允许同名数据源存在（与“移动不校验重名”保持一致的放宽策略）。
涉及模块：数据源后端（`DatasourceServer`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；保存路径中 `dataSourceManage.checkName(dataSourceDTO)` 被注释，约 442/840/849/854/862 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（待核实）。
---
## 后端设计
- `DatasourceServer` 保存链路：注释掉 `dataSourceManage.checkName(dataSourceDTO)`，取消保存时的重名校验。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DatasourceServer.java`：保存路径 `checkName` 调用被注释（CHG-021a~e）。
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
