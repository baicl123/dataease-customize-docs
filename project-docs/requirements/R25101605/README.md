---
需求编号: R25101605
任务名称: 创建文件夹/数据集日志标题修正
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
  - 数据源
任务分类: 日志优化
优先级: 3
登记人: 董婉晴
登记日期: 2025-10-16
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 316c26d3
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-021d
---
# R25101605 - 创建文件夹/数据集日志标题修正
## 任务描述
创建文件夹还是数据集日志都是显示创建数据集。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101605；登记人 董婉晴，登记日期 2025-10-16，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：创建文件夹、创建数据集的操作日志 title 串味，均显示为"创建数据集"，无法区分。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：创建文件夹、创建数据集的操作日志应显示正确的资源类型与操作类型。）
---
## 设计方案
总体设计：补全后端 `DatasourceServer.createFolder` 上的 `@Log` 注解，使"创建文件夹"操作日志记录正确的标题与描述。commit `316c26d3`（「仪表板数据集日志信息优化」）中，本需求对应的修复 hunk 为 `createFolder` 新增 `@Log`。
本需求（创建文件夹/数据集日志标题）对应修复点：
- `DatasourceServer.createFolder`：新增 `@Log(title = "数据源", description = "创建文件夹", businessType = INSERT)`，纠正创建文件夹操作的日志标题（此前缺 @Log，被记为"创建数据集"）。
涉及模块：数据源模块（`datasource/server`）。
为什么这样设计：`@Log` 由 AOP 切面统一落库操作日志，title/description 取注解字面量；此前 `createFolder` 未声明 @Log，按默认/上游逻辑串为"创建数据集"。补 @Log 即修正落库值，零侵入业务逻辑。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DatasourceServer.java`（Server 实现层，声明式注解，未侵入核心类）
---
## 数据库设计
无表结构变更。操作日志仍写入既有系统操作日志表（由 `@Log` 切面落库）。本次仅修正 `createFolder` 调用时写入的 `title`/`description`（"数据源 / 创建文件夹"），不改变表结构。
---
## API设计
- `DatasourceApi.createFolder`（POST，由 `DatasourceServer` 实现）：新增 `@Log` 后，调用该接口创建文件夹时操作日志标题记为「数据源 / 创建文件夹」。
> 说明：需求同时提到"数据集日志"，本 commit 仅修正了 `createFolder`（文件夹）的 @Log；数据集创建相关的日志标题修正未见落在本 commit，可能归属其他 changeset。本需求关联 Change 以实际改动文件映射为准（CHG-021d）。
。 。
---
## 前端设计
页面变化：无前端代码改动。本需求为纯后端 `@Log` 注解修正。
权限控制：无变更。
---
## 后端设计
修改：
- `DatasourceServer.createFolder`：新增 `@Log(title = "数据源", description = "创建文件夹", businessType = INSERT)`。
权限校验：无新增；`createFolder` 既有 `isCreatorAndManager(pid)` 目录管理员校验保留。
事件：无新增。
---
## 实现记录
commit `316c26d3`（Author: liuxingjuan，日期 2025-10-16，说明「仪表板数据集日志信息优化」）**已验证存在于代码仓**。
本需求相关 hunk：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`：`createFolder` 方法新增 `@Log(title = "数据源", description = "创建文件夹", businessType = BusinessType.INSERT)`。此前创建文件夹操作被错误记录为"创建数据集"，此注解将其纠正为"数据源 / 创建文件夹"。
关联变更（已投产）：
- CHG-021d（`datasource` · 数据源 CRUD，含 `DatasourceServer.java`）：`createFolder` 的 @Log 修正即落在此 Change 内 → **硬匹配**（commit 实证 + hunk 比对）。
- 同 commit 还修改 `DataVisualizationServer`(CHG-026，仪表板/大屏重命名/移动日志)、`SysAuthShareController`(CHG-009，数据集权限更新日志)、`SysAuthDrShareController`(CHG-010，描述微调)，其 hunk 分别对应其它日志问题，与本需求（创建文件夹/数据集日志标题）无直接对应关系，故不列入。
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
