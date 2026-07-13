# R260320019 API 设计

> 修复未打开sheet没有默认长度问题（commit `b9de531b`）

## 接口变更说明

本需求为**纯前端**修复，未新增或变更任何后端接口。

### 相关前端逻辑

- 文件：`core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
- 新增 `normalizeFieldDefaults` / `normalizeSheetFieldDefaults` / `mergeSheetFields`，将字段默认配置（文本长度 4000、整数精度 19/小数 0、浮点精度 27/小数 8）统一在解析 sheet 字段时应用，保证未点开的 sheet 字段也带默认值，避免保存时缺省长度报错。
- `handleNodeClick` 由原内联默认配置改为调用 `normalizeSheetFieldDefaults(data)`。

