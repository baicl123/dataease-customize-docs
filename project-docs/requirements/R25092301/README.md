---
需求编号: R25092301
任务名称: 创建回收站（删除资源逻辑删除）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2025/9/23 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-13
关联Change:
  - CHG-018
  - CHG-021
  - CHG-022
---
# R25092301 - 创建回收站（删除资源逻辑删除）
## 任务描述
创建回收站，删除资源时为逻辑删除（而非物理删除），支持后续恢复/彻底清理。
## 背景
原资源删除多为物理删除，误删不可恢复。需引入逻辑删除机制，删除的资源进入回收站（标记删除状态），由 `LogicalDeleteService` 统一维护。
> ⚠️ **数据质量待核实**：CSV 未登记 commit id，无法 `git show` 核对；以下基于 `LogicalDeleteService` 及 R260113004 中引用推断。
## 设计方案
引入 `LogicalDeleteService.isLogicalDeleted(id, type)` 统一判断逻辑删除状态；数据集/数据源/可视化资源删除改为逻辑删除，并提供回收站查询/恢复/彻底删除能力。
## 数据库设计
资源表增加逻辑删除标记字段（如 `delete_flag`/`deleted`），由 `LogicalDeleteService` 读写。
## API设计
无新增或变更的 HTTP 接口（删除接口语义由物理删除改为逻辑删除；回收站查询复用既有列表接口带删除标记过滤）。
## 前端设计
（待核实）资源树删除后进入回收站；回收站页面提供恢复/彻底删除入口。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/server/LogicalDeleteService.java`
- `isLogicalDeleted(id, type)`：判断指定资源是否已被逻辑删除。
- `DatasetTreeServer` / `DatasourceServer` / `DataVisualizationServer` 删除改为逻辑删除，统计子资源时过滤逻辑删除项（见 R260113004）。
## 实现记录
> 无 commit 可核对，以下基于 `LogicalDeleteService` 及 R260113004 引用推断（待核实）：
- 逻辑删除服务 `LogicalDeleteService` 存在，并被各资源 Server 用于删除/计数过滤。
## 测试与验收
- 删除资源：进入回收站（逻辑删除），可恢复。
- 彻底删除：物理清除。
- 回归：删除文件夹时不再误报"包含资源"（见 R260113004）。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R260113004（逻辑删除过滤）
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/LogicalDeleteService.java`
