# R260320006 API 设计

> 列重名告警与表名校验增强（commit `f0af49dd`）

## 接口变更说明

本需求未新增独立接口，但对既有 Excel 上传预览接口增加了参数，并调整了字段名校验时机。

### 接口清单

- **POST** `/datasource/uploadChunkFile`（既有，参数扩展）
  - 新增可选参数：`headerRanges`（String，前端传入的表头行范围 JSON，格式 `[{ excelLabel, headerStartRow, headerEndRow }]`）。
  - 行为变化：预览阶段优先使用 `headerRanges` 解析表头范围（`resolvePreviewHeaderRanges`），编辑场景回查已存在数据源配置。
  - 字段名校验：预览阶段由“直接抛错阻断”改为仅告警（`logDuplicateExcelFieldWarnings`，记录 `sheet.duplicateFields`）；真正强校验（重复则 `DEException`）下沉到保存/更新前的 `validateExcelFieldNames`。
- **GET** `/datasource/checkExcelTableName`（表名校验，由 R260320010 同批新增，本需求放开表名正则配合）
  - 表名正则由 `^[A-Za-z][A-Za-z0-9_]{0,63}$` 放宽为 `^[\\p{L}][\\p{L}\\p{N}_]{0,63}$`，支持中文/Unicode 字母开头的表名。

### 前端调用

- `ExcelDetail.vue`：预览阶段展示重复字段告警（`duplicate_header_fields_warning`），不阻断用户调整标题行范围；表名输入后实时校验。

