# R260320016 API 设计

> 修复设置列权限后excel没法保存问题（commit `11a58bcb`）

## 接口变更说明

本需求**未新增或变更**任何接口。仅 `DatasetSQLManage` 在生成 union SQL 时增加真实数据源读权限校验，并把数据源类型判定由执行引擎上下文（`dsMap` + `h2` 兜底）改为真实业务数据源类型。

### 受影响链路（无接口变化）

- 数据集保存 / 预览（含列权限的数据集）生成 union SQL 时，现在对每个子数据集的真实数据源 `datasourceId` 调 `checkDatasourceReadPermission`（读权限校验），并使用 `getCoreDatasource(dsId).getType()` 作为真实数据源类型参与列权限入口匹配。
- 修复了「列权限 + Excel 数据集」因类型误判为 `h2` 导致保存失败的问题。

