# R260123004 API 设计

> 数据源支持多 Schema 表权限限制（commit `0b26b999`）

## 新增接口

### POST /datasource/getTableFieldBySchema

按 `schema.table` 形式自动解析 schema 后获取字段列表。

请求体：

```json
{
  "datasourceId": "985188400292302848",
  "tableName": "test.customers"
}
```

- `tableName` 可为裸表名或 `schema.table` 形式。
- 后端通过 `TableUtils.parseQualifiedName` 解析出 schema，写入 `schema` 参数后复用 `getTableField` 逻辑（含权限校验与字段查询）。

响应：字段列表（`List<TableField>`），结构同 `/datasetData/tableField`。

前端封装（`core/core-frontend/src/api/dataset.ts`）：

```ts
export const getTableFieldBySchema = async (data): Promise<IResponse> => {
  return request.post({ url: '/datasource/getTableFieldBySchema', data }).then(res => res?.data)
}
```

## 变更接口

### POST /datasetData/tableField

- 内部 `DatasourceServer.getTableField` 增强：新增可选 `schema` 参数；当传入 schema 时：
  - MySQL 家族（mysql/mariadb/tidb/starrocks/doris）：切换 `dataBase` 字段（hostName 模式）或改写 `jdbcUrl` 中的数据库段（jdbcUrl 模式）。
  - 其他类型（Oracle/PG/SQLServer/DB2 等）：覆盖 `schema` 字段。
- 列权限配置（authColumns.vue）由原先直接调用 `getTableField` 改为调用 `getTableFieldBySchema`，从而支持多 schema 字段获取。

## 既有接口（行为保留）

### POST /datasource/getSchemas

按数据源类型适配返回可浏览的 schema 列表，逻辑保持。
