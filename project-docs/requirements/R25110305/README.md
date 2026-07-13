---
需求编号: R25110305
任务名称: 仪表板/数据大屏/数据集逻辑删除
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
  - 数据大屏
  - 数据集
任务分类: 功能拓展与增强
优先级: 3
登记人: 罗春
登记日期: 2025-11-03
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id:
  - 2f60b3d3
投产日期: 2026-01-08
updated: 2026-07-10
关联Change:
  - CHG-018
  - CHG-021d
  - CHG-026
---
# R25110305 - 仪表板/数据大屏/数据集逻辑删除
## 任务描述
仪表板、数据大屏、数据集增加逻辑删除。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25110305；登记人 罗春，登记日期 2025-11-03，投产日期 2026-01-08。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：原有删除为物理删除，误删后不可恢复；引入逻辑删除（墓碑）以便保留数据、支持后续恢复与审计。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集/数据源/仪表板/大屏删除改为逻辑删除，登记墓碑并记录删除人与时间，查询/详情在已逻辑删除时阻断或返回空。）
---
## 设计方案
总体设计：引入统一逻辑删除服务 `LogicalDeleteService`，对数据集、数据源、可视化（仪表板/大屏）三类资源实现逻辑删除：
- 删除时先清理权限分享（`sysAuthService.removeOne`），再登记逻辑删除墓碑（`addLogicalDeleteRecord`），最后记录操作日志；物理数据暂不清除（保留恢复可能）。
- 查询/详情类接口对"已逻辑删除"资源做拦截（抛异常或返回空），避免前台访问到已删除资源。
涉及模块：
- 数据集：`DatasetGroupManage.java` / `DatasetTreeServer.java`（CHG-018）
- 数据源：`DataSourceManage.java`（CHG-021d）
- 可视化：`CoreVisualizationManage.java` / `DataVisualizationServer.java` / `ExtDataVisualizationMapper.java`（CHG-026）
为什么这样设计：复用统一 `LogicalDeleteService` 墓碑机制，三类资源一致处理，最小化侵入。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：上述后端 Manage/Server/Mapper 类
---
## 数据库设计
复用统一逻辑删除服务，登记逻辑删除墓碑记录（含资源 id、类型、删除人、删除时间）。无新增业务表结构变更（沿用 `LogicalDeleteService` 既有逻辑删除记录表）。
---
## API设计
新增/变更接口：
- `POST deleteLogic/{id}`（DatasetTreeServer）：数据集逻辑删除端点（替代原物理删除 `delete` 调用 `deleteLogic`）。
- 可视化逻辑删除经由 `DataVisualizationServer.deleteLogic(dvId, busiFlag)` → `coreVisualizationManage.logicalDelete`。
详见 [api.md](api.md)。
---
## 前端设计
页面变化：删除交互仍走原删除入口，后端改为逻辑删除；无明确前端专属改动（删除按钮/弹窗沿用既有）。
权限控制：无新增（删除前仍清理权限分享记录）。
---
## 后端设计
修改：
- `DatasetGroupManage`：
  - 新增 `deleteLogic(id)`：权限清理 → `recursionLogicalDelete(id)`（栈遍历登记墓碑） → 记录操作日志。
  - 新增 `recursionLogicalDelete(id)`：栈式深度遍历，对每个未逻辑删除的子节点调用 `logicalDeleteService.addLogicalDeleteRecord(id,"dataset",...)`。
  - `getForCount/getDetail/getDatasetGroupInfoDTO`：查询前若 `isLogicalDeleted(id,"dataset")` 则抛 `DEException`；`getDatasetGroupInfoDTONolimit` 返回 null。
- `DatasetTreeServer.delete(id)` → 改为调用 `deleteLogic(id)`；新增 `deleteLogic/{id}` 端点。
- `DataSourceManage`：逻辑删除校验由 `return null` 改为 `DEException.throwException("数据源已经被删除")`。
- `CoreVisualizationManage`：新增 `logicalDelete(id)`（栈遍历收集 delIds → 权限清理 → `logicalDeleteDvBatch` → `batchAddLogicalDeleteRecord(...,"dashboard",...)`）。
- `ExtDataVisualizationMapper`：新增 `logicalDeleteDvBatch(ids, deleteTime, deleteBy)`。
- `DataVisualizationServer.deleteLogic` → 调用 `logicalDelete`（原 `delete` 注释保留）。
> (3.4) 源码核实：物理删除方法 `recursionDel` 仍保留未删；逻辑删除为新增路径，二者并存。
---
## 实现记录
commit `2f60b3d3`（Author: czl，2025-11-28，说明「数据集和仪表板的逻辑删除」）**已验证存在于代码仓**。
改动文件（6 个，+90/-15 数据集侧，另含可视化侧）：
- `dataset/manage/DatasetGroupManage.java`（+90/-15）：`deleteLogic` / `recursionLogicalDelete` 新增 + 4 处查询守卫。
- `dataset/server/DatasetTreeServer.java`：`delete()` 改调 `deleteLogic`；新增 `deleteLogic/{id}`。
- `datasource/manage/DataSourceManage.java`：逻辑删除校验抛异常。
- `visualization/dao/ext/mapper/ExtDataVisualizationMapper.java`：新增 `logicalDeleteDvBatch`。
- `visualization/manage/CoreVisualizationManage.java`：新增 `logicalDelete`。
- `visualization/server/DataVisualizationServer.java`：`deleteLogic` 改调 `logicalDelete`。
关联变更（已投产）：
- `DatasetGroupManage.java` / `DatasetTreeServer.java` → **CHG-018** → **硬匹配（commit 实证）**。
- `DataSourceManage.java` → **CHG-021d** → **硬匹配（commit 实证）**。
- `ExtDataVisualizationMapper.java` / `CoreVisualizationManage.java` / `DataVisualizationServer.java` → **CHG-026** → **硬匹配（commit 实证）**。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 统一逻辑删除服务：`io.dataease.datasource.server.LogicalDeleteService`
