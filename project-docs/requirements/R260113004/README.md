---
需求编号: R260113004
任务名称: 文件夹下已删除资源仍显示包含资源修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/1/13 15:40
开发跟进人: 董婉晴
测试跟进人: 罗春
投产日期: 2026年1月22日
commit-id:
  - 619f6b8
updated: 2026-07-13
关联Change:
  - CHG-018
  - CHG-021
---
# R260113004 - 文件夹下已删除资源仍显示包含资源修复
## 任务描述
文件夹下资源已经删除（逻辑删除），但删除该文件夹时仍显示"包含资源"，导致无法删除或提示不准确。
## 背景
删除文件夹时统计子资源数量（`folderCount`/`dataSourceCount` 等）未排除已被逻辑删除的子项，逻辑删除的资源仍被计入，造成"包含资源"误报。
## 目标
统计文件夹子资源时排除逻辑删除项，使删除确认信息准确。
## 设计方案
在 `DatasetTreeServer` / `DatasourceServer` / `DataVisualizationServer` 统计子节点时，使用 `LogicalDeleteService.isLogicalDeleted(id, type)` 过滤已逻辑删除的子项。
## 数据库设计
无数据库结构变更（复用逻辑删除标记）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
- `core/core-backend/src/main/java/io/dataease/dataset/server/DatasetTreeServer.java`（CHG-018）：统计子文件夹/数据集前用 `logicalDeleteService.isLogicalDeleted(child.getId(), "dataset")` 过滤 `validChildren`。
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021）：统计子数据源前用 `isLogicalDeleted(subDs.getId(), "datasource")` 过滤 `validSubDatasources`。
- `core/core-backend/src/main/java/io/dataease/visualization/server/DataVisualizationServer.java`：同类新增 `LogicalDeleteService` 依赖并对可视化资源做逻辑删除过滤。
## 实现记录
> 以下基于 `git show 619f6b8`（commit message：文件夹下资源已删除仍显示包含资源，作者 dwq，2026-01-14）的真实改动：
- 三个 Server 注入 `LogicalDeleteService`，将子节点列表 `stream().filter(child -> !isLogicalDeleted(...)).collect(...)` 后再统计 `folderCount`/`dataSourceCount` 等。
## 测试与验收
- 文件夹下资源已被逻辑删除：删除该文件夹时不再提示"包含资源"。
- 文件夹下仍有有效资源：提示与计数正常。
- 回归：数据集/数据源/可视化资源的删除与计数不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-backend/src/main/java/io/dataease/dataset/server/DatasetTreeServer.java`
