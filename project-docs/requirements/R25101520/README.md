---
需求编号: R25101520
任务名称: 文件夹/数据源移动日志标题修正
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 数据集
  - 仪表板
  - 数据大屏
任务分类: 日志优化
优先级: 3
登记人: 董婉晴
登记日期: 2025-10-15
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 316c26d3
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-021d
  - CHG-026
---
# R25101520 - 文件夹/数据源移动日志标题修正
## 任务描述
无论是文件夹移动还是数据源移动，日志都是显示数据源移动。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101520；登记人 董婉晴，登记日期 2025-10-15，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：操作日志（sys_log）中文件夹/数据源的创建、移动等操作的 title/description 串味，均显示为"数据源移动"，无法区分实际操作，影响审计追溯。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：操作日志中各类资源（文件夹、数据源、数据集、仪表板/大屏）的创建/移动/重命名应显示正确的资源类型与操作类型。）
---
## 设计方案
总体设计：通过补全/修正后端方法上的 `@Log` 注解（`io.dataease.modify.aspect.annotation.Log`，含 `title`/`description`/`businessType`），使操作日志写入正确的标题与描述。本次改动集中在 commit `316c26d3`（「仪表板数据集日志信息优化」），按代码意图拆分到三个需求各自的归属 hunk。
本需求（文件夹/数据源移动日志标题）对应的修复点：
- `DatasourceServer.createFolder`：新增 `@Log(title = "数据源", description = "创建文件夹", businessType = INSERT)`，纠正文件夹创建操作的日志标题（此前未打 @Log，按默认/上游逻辑串为数据源移动）。
- `DataVisualizationServer.updateBase`（重命名）/ `move`（移动）：新增 `@Log(title = "#request.type", description = "重命名仪表板(数据大屏)"/"移动仪表板(数据大屏)", businessType = UPDATE)`。`#request.type` 为 SpEL 表达式，取实际资源类型（仪表板/数据大屏），使移动/重命名日志标题正确。
涉及模块：数据源模块（`datasource/server`）、可视化模块（`visualization/server`）。
为什么这样设计：`@Log` 由 AOP 切面统一将操作日志记录到系统操作日志表，title/description 取注解字面量或 SpEL 表达式；此前部分方法缺 @Log 或使用错误的 SpEL（如取空值），导致日志标题串味。修正注解即修正落库值，零侵入业务逻辑。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`DatasourceServer.java`、`DataVisualizationServer.java`（均为 Server 实现层，未侵入核心领域类；@Log 为声明式注解）
---
## 数据库设计
无表结构变更。操作日志仍写入既有系统操作日志表（由 `@Log` 切面落库，典型为 `sys_log` 类表）。本次仅修正写入的 `title`/`description` 取值，不改变表结构、字段或索引。
---
## API设计
接口本身未新增/变更，仅在被调用方法的日志切面取值被修正：
- `DatasourceApi.createFolder`（POST，由 `DatasourceServer` 实现）：新增 `@Log` 后，调用该接口创建文件夹时操作日志标题记为「数据源 / 创建文件夹」。
- `DataVisualizationApi.updateBase`（POST，重命名）：操作日志标题记为「{type} / 重命名仪表板(数据大屏)」。
- `DataVisualizationApi.move`（POST，移动）：操作日志标题记为「{type} / 移动仪表板(数据大屏)」。
详细接口见 [api.md](api.md)。
---
## 前端设计
页面变化：无前端代码改动。本需求为纯后端 `@Log` 注解修正，影响的是操作日志的内容准确性，不改变任何页面、按钮或交互。
权限控制：无变更。
---
## 后端设计
新增/修改：
- `DatasourceServer.createFolder`：新增 `@Log(title="数据源", description="创建文件夹", businessType=INSERT)`。
- `DataVisualizationServer.updateBase`：新增 `@Log(title="#request.type", description="重命名仪表板(数据大屏)", businessType=UPDATE)`。
- `DataVisualizationServer.move`：新增 `@Log(title="#request.type", description="移动仪表板(数据大屏)", businessType=UPDATE)`。
权限校验：无新增；沿用既有鉴权。
事件：无新增。
---
## 实现记录
commit `316c26d3`（Author: liuxingjuan <liuxingjuan@noreply.gitcode.com>，日期 2025-10-16，说明「仪表板数据集日志信息优化」）**已验证存在于代码仓**。
本需求相关 hunk：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`：`createFolder` 方法新增 `@Log(title = "数据源", description = "创建文件夹", businessType = BusinessType.INSERT)`。
- `core/core-backend/src/main/java/io/dataease/visualization/server/DataVisualizationServer.java`：
  - `updateBase` 新增 `@Log(title = "#request.type", description = "重命名仪表板(数据大屏)", businessType = UPDATE)`。
  - `move` 新增 `@Log(title = "#request.type", description = "移动仪表板(数据大屏)", businessType = UPDATE)`。
关联变更（已投产）：
- CHG-021d（`datasource` · 数据源 CRUD，含 `DatasourceServer.java`）：`createFolder` 的 @Log 修正属此 Change。
- CHG-026（`visualization` · 可视化层级树查询，含 `DataVisualizationServer.java`）：`updateBase`/`move` 的 @Log 修正属此 Change。
- 同 commit 还触碰 `SysAuthShareController`(CHG-009，对应 R25101607)、`SysAuthDrShareController`(CHG-010，description 由"更新数据源编辑权限"改为"更新数据源权限")，其 hunk 分别对应"数据集/数据源权限更新日志"，与本需求（移动/创建日志标题）无直接对应关系，故不列为本需求关联 Change。
> 匹配判定：基于 hunk 级代码意图的**硬匹配**（commit 实证 + 逐 hunk 比对），非文件级粗匹配。
> 说明：需求原文聚焦"文件夹/数据源移动"，而 commit 对数据源的具体修复落在 `createFolder`（创建）的 @Log；数据源移动的后端逻辑（`move` 复用 `isCreatorAndManager` 校验）未在本 commit 增加 @Log。本需求关联 Change 以实际改动文件映射为准（CHG-021d + CHG-026）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 董婉晴）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
