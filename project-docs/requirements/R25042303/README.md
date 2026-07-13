---
需求编号: R25042303
任务名称: 新增数据源校验/保存报错补充日志
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 陈泽林
登记日期: 2025/4/23 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: ""
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R25042303 - 新增数据源校验/保存报错补充日志
## 任务描述
来自腾讯文档：新增数据源时，在“校验”和“保存”数据源时的报错信息需记录到日志中。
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
在数据源“校验（validate）”与“保存（save）”链路的异常分支补充 `log.error`，将报错信息（含数据源 ID、异常消息、堆栈）写入应用日志，便于排障。
涉及模块：数据源后端（`DatasourceServer`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；保存/校验路径已有 `log.info/error`，如 495/498 文件夹权限、694/697 数据源权限、722/740 Excel 文件删除）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（行为变化为后端日志增强）。
---
## 后端设计
- `DatasourceServer`：在保存/校验的异常分支增加 `log.error` 记录，输出数据源 ID 与异常详情。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DatasourceServer.java`：保存/校验路径的 `log.info/error` 日志点（CHG-021a~e）。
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
