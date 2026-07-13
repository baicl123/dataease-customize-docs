---
需求编号: R25091905
任务名称: 删除数据源时级联删除授权表与授权列
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/19 0:00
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
  - CHG-010
---
# R25091905 - 删除数据源时级联删除授权表与授权列
## 任务描述
来自腾讯文档：删除数据源时，将授权表和授权列都删除。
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
删除数据源时，需要把其关联的数据源授权记录（授权表 `sys_auth_dr_share`）以及列级授权记录（授权列，即列权限记录）一并清理，避免产生孤儿授权数据。
级联删除的核心实现位于 `SysAuthDrShareServiceImpl`：
- `deleteAllDrAuth(dataResourceId, userId)`（约 98 行）→ `deleteAllDrAuthWithVisited`（约 117 行，递归遍历子树）→ `deleteDataSourceInternal`（约 1279 行）。
- `deleteDataSource(resourceId, userId)`（约 1269 行）→ 同样调用 `deleteDataSourceInternal`。
- `deleteDataSourceInternal` 内部：
  - `sysAuthDrShareMapper.deleteAuthTables(resourceId, userId)` —— 删除授权表（`sys_auth_dr_share`）中该数据源的授权行；
  - `sysAuthDrShareMapper.selectColumnIds(...)` 取出该数据源授权的 `column_ids`，再 `sysAuthDrShareMapper.deleteAuthColumns(resourceId, userId, columnIdList)` —— 删除对应的列级授权记录（授权列）。
即“授权表 + 授权列”均在 `deleteDataSourceInternal` 内一并清理，满足需求“将授权表和授权列都删除”。
⚠️ **接线待核实**：在 `DatasourceServer.recursionDel`（删除主流程，约 1037 行）中，`sysAuthDrShareService.deleteDataSource(datasourceId)` 调用（约 1106 行）当前位于一段被注释掉的“物理清理”代码块内（约 1074–1108 行）。当前分支对数据源采用逻辑删除（`logicalDeleteService.addLogicalDeleteRecord`，约 1055 行），物理清理与授权删除调用被注释。因此删除数据源时授权表/列的级联清理在“当前活动删除路径”上需进一步核实触发点（可能依赖逻辑删除清理任务、或 `move` 路径的 `deleteAllDrAuth` 约 382 行，或另有触发入口）。
涉及模块：数据源删除（后端）、数据源授权服务（后端）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；删除主流程 `recursionDel` 约 1037 行、`delete` 约 1033 行；约 1106 行 `deleteDataSource` 调用位于注释块内）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`deleteAllDrAuth` 约 98 行、`deleteAllDrAuthWithVisited` 约 117 行、`deleteDataSource` 约 1269 行、`deleteDataSourceInternal` 约 1279 行、`deleteAuthTables`/`deleteAuthColumns` Mapper 调用）
---
## 数据库设计
无新增表/字段（待核实）；删除时清理既有授权表 `sys_auth_dr_share` 行与列权限记录（通过 `sysAuthDrShareMapper.deleteAuthTables` / `deleteAuthColumns`）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（待核实）。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：新增/完善 `deleteDataSourceInternal`，在删除数据源授权时同时清理授权表行（`deleteAuthTables`）与列级授权记录（`deleteAuthColumns`），由 `deleteAllDrAuth` / `deleteDataSource` 复用。
- `DatasourceServer`：删除流程 `recursionDel` 负责触发（⚠️ 当前活动路径上的调用需核实）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `SysAuthDrShareServiceImpl.java`：`deleteDataSourceInternal` 同时删除授权表与授权列（CHG-010）。
- `DatasourceServer.java`：删除流程预留 `deleteDataSource` 调用（当前位于注释块，CHG-021a~e）。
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
