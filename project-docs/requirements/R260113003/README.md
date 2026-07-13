---
需求编号: R260113003
任务名称: 数据源删除文件夹时排除已逻辑删除记录
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/1/13 15:17
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - 96efe8905
投产日期: 2026年1月22日
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R260113003 - 数据源删除文件夹时排除已逻辑删除记录
## 任务描述
（分支类型：fix bug 修复）文件夹 0013 下的资源已经被删除，删除文件夹提示数据源已被删除，文件夹删除不了。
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
删除数据源文件夹时，查询子资源列表需排除已逻辑删除的记录，否则文件夹因"包含已删除数据源"而误判无法删除。复用 `LogicalDeleteService` 获取逻辑删除 ID 集合并 `notIn` 过滤。
涉及模块：
- 后端：数据源服务 `DatasourceServer`
涉及原版文件：`core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
---
## 数据库设计
无数据库结构变更。逻辑删除记录存于 `core_logical_deleted`（既有机制）。
---
## API设计
无新增/修改对外 API。
。
---
## 前端设计
无前端变更。
---
## 后端设计
- `DatasourceServer.java`：删除文件夹分支中，先 `logicalDeleteService.getLogicalDeletedResourceIds("datasource")` 取已逻辑删除 ID 列表，非空时 `wrapper.notIn("id", deletedIdsList)` 排除，再统计子资源。
---
## 实现记录
commit `96efe8905`（"数据源删除文件夹的时候排除已经逻辑删除的记录"）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e）：
  - 文件夹删除逻辑：查子资源前增加 `deletedIdsList` 排除（`wrapper.notIn("id", deletedIdsList)`）。
源码核实：当前 `DatasourceServer` 删除文件夹已排除逻辑删除子资源。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260119）
- UAT（L6）：已完成（2026/1/20 9:27）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
