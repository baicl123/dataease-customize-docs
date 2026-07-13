# R260320008 API 设计

> Excel合并列与多行表头解析（commit `3ad38f1d`）

## 接口变更说明

本需求**未新增或变更**任何 HTTP 接口，仅在 Excel 解析内部引入多行表头合并能力。

### 受影响内部链路（无接口变化）

- `ExcelUtils.buildMergedHeader(listener, sheetName)`：按列遍历多行表头，将每列在各表头行的值用 `_` 拼接为最终字段名（如“销售”+“Q1” → “销售_Q1”）；空标题列抛错。
- `ExcelUtils.buildMergedCsvHeader(headerRows)`：CSV 多行表头同样按列拼接。
- `ExcelUtils.buildPreviewFieldKeys(fieldArray)`：预览阶段生成唯一字段键，避免重复字段名后写覆盖前写（重复追加 `_2` / `_3`…）。
- 解析链路启用 EasyExcel `extraRead(CellExtraTypeEnum.MERGE)`，新增 `fillMergedHeaderCells` / `fillMergedCells` 填充表头区合并单元格。
- 前端 `ExcelDetail.vue` 支持手动指定表头开始/结束行并“重新解析标题”（`reparse_header_rows`），`mergeReparsedSheets` 合并重解析结果。
- `ExcelSheetData`（SDK）承载 `headerStartRow` / `headerEndRow` 等手动指定的表头范围。

