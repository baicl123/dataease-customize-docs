---
需求编号: R25251605
任务名称: 移动数据源不校验重名
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/5/16 0:00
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
# R25251605 - 移动数据源不校验重名
## 任务描述
来自腾讯文档：当数据源移动时会校验是否有重名，我们的设计是对重名不进行校验。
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
明确“移动数据源”场景不校验重名（与“在同一目录下新建/重命名”区分）。`DatasourceServer.move`（约 330 行）仅校验目标目录（`pid`）合法性（目录必选、不能移动到自身/自身的子孙），不做重名校验；独立的 `checkRepeat`（约 218 行）仅用于特定重名检查入口，移动流程不调用。
涉及模块：数据源后端（`DatasourceServer`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；`move` 约 330 行、`checkRepeat` 约 218 行）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（待核实，移动交互复用既有逻辑）。
---
## 后端设计
- `DatasourceServer.move`：仅做 `pid` 合法性校验（目录必选、不能移动到自身/子孙），不校验重名，符合“移动不校验重名”的设计。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DatasourceServer.java`：`move` 方法重名校验缺失（设计如此）、`checkRepeat` 独立入口（CHG-021a~e）。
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
