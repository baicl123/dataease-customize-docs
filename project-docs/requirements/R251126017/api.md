# R251126017 - API 设计

受影响逻辑：
- 字段枚举（FieldEnum）获取：DatasetDataManage 内部通过 DatasetSQLManage 构建字段枚举 SQL。

变更说明：
- 未新增路由。将字段枚举 SQL 构建从 `getUnionSQLForEdit`（带权限校验）切换为 `getUnionSQLForEditNoPermission`（第 385 行，跳过权限校验）。
- 影响范围：查询组件下拉等依赖字段枚举的前端控件，在"仅查看"授权下可正常加载枚举数据；图表/明细数据仍受查看权限约束。
