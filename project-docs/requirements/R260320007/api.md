# R260320007 API 设计

> Excel新增数据开始行（commit `10500ee2`）

## 接口变更说明

本需求**未新增或变更**任何 HTTP 接口，仅在既有 Excel 解析/保存链路中扩展“数据开始行（dataStartRow）”参数。

### 受影响内部链路（无接口变化）

- `ExcelUtils.HeaderRange` 新增 `dataStartRow`；所有读取链路（Excel / CSV / 流式 / 预览）基于 `HeaderRange` 仅从 `dataStartRow` 起采集数据。
- `DatasourceServer.save` / `update` Excel 分支新增 `validateExcelHeaderRanges(requestData)`：校验 `headerStartRow ≤ headerEndRow`、`dataStartRow > headerEndRow`、表头跨度 ≤ 20。
- `buildHeaderRangeMap` 重构为基于 `JsonNode`（支持 dataStartRow），`parseHeaderRangeMap` 增加 `failOnInvalidJson`。
- `ExcelSheetData`（SDK）新增 `dataStartRow` 字段，随配置在前后端之间传递。
- 前端 `ExcelDetail.vue` 新增“数据开始行”输入框与校验，并随表头范围一起提交/回显（`buildHeaderRangesPayload` 含 `dataStartRow`）。

