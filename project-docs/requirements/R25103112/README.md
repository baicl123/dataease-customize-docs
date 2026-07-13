---
需求编号: R25103112
任务名称: 数据集列顺序与SQL一致
任务状态: 待投产
系统: BI
功能模块:
  - 数据集
任务分类: 可用性优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-31
开发跟进人: 刘兴娟
测试跟进人: 刘兴娟
commit-id:
  - 32ca5b05f
updated: 2026-07-10
---
# R25103112 - 数据集列顺序与SQL一致
## 任务描述
数据集的列顺序和sql里写的一致。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25103112；登记人 罗春，登记日期 2025-10-31。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集预览/刷新时，数据列展示顺序与 SQL 中字段书写顺序不一致，影响阅读与核对。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集预览的数据列顺序应与 SQL（union 内层字段）顺序保持一致。）
---
## 设计方案
总体设计：在数据集预览/字段构建环节，按 SQL（union 内层字段 `unionFields`）的顺序对数据列与字段做重排，使展示顺序与 SQL 一致。
涉及改动（commit `32ca5b05f`，by lxj）：
- `DatasetDataManage.java`：
  - 预览数据构造：由直接 `map.put("data", data)` 改为 `buildPreviewData(data, fields, ...)`，注释"按fields顺序排列数据列"。
  - `buildFieldName`：新增按 `unionFields` 顺序对 `fields` 排序的逻辑（注释"确保刷新时数据列顺序与 SQL 列顺序一致"）。
- `locales/tw.ts`：繁体 i18n 文案修正（如 `field_precision`/`field_scale` 等），属同 commit 附带的 i18n 修复。
涉及模块：数据集模块（`dataset/manage`）、前端国际化（`locales/tw.ts`）。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`DatasetDataManage.java`、`locales/tw.ts`
---
## 数据库设计
无数据库修改。本需求为数据集预览数据列的顺序重排，不改变任何表、字段或索引。
---
## API设计
数据集预览/字段接口未新增或变更签名，仅后端 `DatasetDataManage` 内部重排数据列顺序。详细接口见 [api.md](api.md)。
---
## 前端设计
页面变化：数据集预览页数据列顺序随后端重排后与 SQL 一致，前端无需额外逻辑（i18n 部分修正了繁体文案，不影响布局）。
权限控制：无变更。
---
## 后端设计
修改：
- `DatasetDataManage.buildPreviewData` / `buildFieldName`：按 fields / unionFields 顺序重排数据列与字段。
权限校验：无新增。
事件：无新增。
---
## 实现记录
commit `32ca5b05f`（Author: lxj <liuxingjuan@noreply.gitcode.com>，日期 2026-04-14，说明「修改字段选择选择语言为繁体显示为英文的问题」）**已验证存在于代码仓**。
本需求相关 hunk（`DatasetDataManage.java`）：
- 预览数据构造：
  ```java
  // 重新构造data，按fields顺序排列数据列
  Map<String, Object> previewData = buildPreviewData(data, fields, desensitizationList, encode);
  map.put("data", previewData);
  ```
- `buildFieldName` 新增排序：
  ```java
  // 按 unionFields 的顺序排序 fields，确保刷新时数据列顺序与 SQL 列顺序一致
  List<DatasetTableFieldDTO> sortedFields = new ArrayList<>(fields);
  sortedFields.sort((a, b) -> { /* 按 unionFields 中索引定位 a/b 顺序 */ });
  fields.clear();
  fields.addAll(sortedFields);
  ```
同 commit 另改 `locales/tw.ts`（繁体 i18n 文案修正），与本需求（列顺序）无直接关系，属附带修复。
> 源码核实说明（3.4）：仅看 commit message 易误判为"纯 i18n 修复"；但完整 diff 显示 `DatasetDataManage.java` 确实包含"列顺序与 SQL 一致"的实现（数据列重排 + 字段按 unionFields 排序），与本需求描述吻合。故**非冲突**，本需求对应代码已实现（状态为待投产，尚未在清单标记已投产）。
> 关联 Change：本需求状态为"待投产"，按规则不做 (3.3) 匹配，故 `关联Change` 留空。仅记录 commit 实证文件。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 刘兴娟）
- UAT（L6）：（待补充，待投产）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
