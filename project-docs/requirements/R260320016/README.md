---
需求编号: R260320016
任务名称: 修复设置列权限后excel没法保存问题
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/26 15:45
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - 11a58bcb
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-017
---
# R260320016 - 修复设置列权限后excel没法保存问题
## 任务描述
给数据集设置列权限后，Excel 数据集无法保存（保存报错）。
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
根因：在有列权限的 Excel 数据集生成 union SQL 时，代码基于执行引擎上下文 `dsMap` 取 `schemaAlias` 与数据源类型，并对缺失类型用 `h2` 兜底。当 Excel 上游映射缺失时，`dsType` 被误判为 `h2`，导致列权限入口匹配与后续保存失败。
方案（在 `DatasetSQLManage` 生成 union SQL 的多处统一改造）：
- 在取 `schema` 之前新增 `checkDatasourceReadPermission(datasetTable.getDatasourceId())`：对**真实业务数据源**做读权限校验，避免复用执行引擎上下文时跳过数据源权限控制。
- `dsMap.get(...).getSchemaAlias()` 改为 `resolveDatasourceSchemaDTO(dsMap, ...)` 安全解析。
- 列权限入口匹配 / 字段权限匹配时，原 `h2` 兜底改为 `coreDatasource = dataSourceManage.getCoreDatasource(dsId); dsType = coreDatasource == null ? null : coreDatasource.getType()`，使用真实数据源类型。
涉及原版文件（侵入数据集 SQL 拼装核心类）：
- `core/core-backend/src/main/java/io/dataease/dataset/manage/DatasetSQLManage.java`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，仅后端 SQL 拼装与权限校验逻辑变化。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `DatasetSQLManage`：在 union SQL 生成的 4 处（含 edit SQL 等）入口新增 `checkDatasourceReadPermission(dsId)`；`schema` 取数改用 `resolveDatasourceSchemaDTO`；`dsType` 由 `h2` 兜底改为 `getCoreDatasource(dsId).getType()`。
- 新增 `private void checkDatasourceReadPermission(Long datasourceId)`：构造 `BusiPerCheckDTO`（id、AuthEnum.READ），调用 `corePermissionManage.checkAuth(dto)`，未通过抛 `i18n_no_datasource_permission`。
---
## 实现记录
commit `11a58bcb`（主题：修复设置列权限后excel没法保存问题，作者 czl，2026-03-26）：
- `DatasetSQLManage.java`：4 处新增 `checkDatasourceReadPermission`；`resolveDatasourceSchemaDTO` 取代 `dsMap.get().getSchemaAlias()`；`getCoreDatasource` 真实类型取代 `h2` 兜底；新增 `checkDatasourceReadPermission` 方法（70 行新增 / 27 行删除）。
关键代码：
```java
private void checkDatasourceReadPermission(Long datasourceId) {
    BusiPerCheckDTO dto = new BusiPerCheckDTO();
    dto.setId(datasourceId);
    dto.setAuthEnum(AuthEnum.READ);
    boolean checked = corePermissionManage.checkAuth(dto);
    if (!checked) {
        DEException.throwException(Translator.get("i18n_no_datasource_permission"));
    }
}
// 列权限入口匹配使用真实数据源类型
CoreDatasource coreDatasource = dataSourceManage.getCoreDatasource(dsId);
dsType = coreDatasource == null ? null : coreDatasource.getType();
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 刘兴娟，测试状态 已完成。
- UAT（L6）：测试状态 已完成。
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-017
---
