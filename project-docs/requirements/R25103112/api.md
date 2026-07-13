# R25103112 - API 明细

> 本需求为数据集预览数据列顺序重排，**接口未新增/变更签名**，仅后端 `DatasetDataManage` 内部重排数据列与字段顺序。

## 数据集预览/字段接口（DatasetApi 系列）
- 预览数据构造：`DatasetDataManage` 由直接 `map.put("data", data)` 改为 `buildPreviewData(data, fields, desensitizationList, encode)`，注释"按fields顺序排列数据列"。
- 字段构建：`buildFieldName` 新增按 `unionFields`（SQL 内层字段）顺序对 `fields` 排序的逻辑，注释"确保刷新时数据列顺序与 SQL 列顺序一致"。
- 效果：数据集预览的数据列展示顺序与 SQL（union 内层字段）顺序保持一致。

## 附带修复（同 commit，非本需求）
- `locales/tw.ts`：繁体 i18n 文案修正（`field_precision`/`field_scale` 等），属同 commit 附带的 i18n 修复，与本需求（列顺序）无直接关系。
