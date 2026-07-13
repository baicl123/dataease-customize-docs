# R260320009 API 设计

> 字段支持自定义精度与浮点数（commit `4188abbe`）

## 接口变更说明

本需求**未新增或变更**任何 HTTP 接口，仅调整建表列类型定义逻辑与国际化文案。

### 受影响内部链路（无接口变化）

- `H2EngineProvider`：整数（case 2）由 `bigint` 改为 `buildDecimalType(tableField, 19, 0)`；小数（case 3）由 `decimal(27,8)` 改为 `buildDecimalType(tableField, 27, 8)`。
- `OracleEngineProvider`：整数（case 2）由 `NUMBER(19,0)` 改为 `buildNumberType(tableField, 19, 0)`；小数（case 3）由 `NUMBER(27,8)` 改为 `buildNumberType(tableField, 27, 8)`。
- 二者均通过 `normalizePrecision`（默认 ≤38）/ `normalizeScale`（≤precision）读取 `TableField` 的 `precision` / `scale`；旧数据/未传精度时沿用历史默认值兜底，避免升级后建表结果突变。
- 国际化（FE-META）新增 `field_precision` / `field_scale` / `number_precision_required` / `number_scale_invalid`，并放开表名命名提示中的中文支持。

