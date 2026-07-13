---
需求编号: R260320007
任务名称: Excel新增数据开始行
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/24 18:27
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - 10500ee2
updated: 2026-07-10
关联Change:
  - CHG-020
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-007
  - CHG-FE-META
  - CHG-SDK-DS
---
# R260320007 - Excel新增数据开始行
## 任务描述
来自腾讯文档：新增数据开始行。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：Excel 表头与数据之间常存在空行或说明行，仅以“表头结束行”无法精确界定数据起始位置。新增“数据开始行”配置，明确表头结束行之后、数据真正开始的行号，使解析跳过表头与数据之间的间隔行。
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
在既有“表头开始行 / 表头结束行”基础上扩展“数据开始行（dataStartRow）”：
- 后端 `ExcelUtils.HeaderRange` 增加 `dataStartRow`（1-based，默认 `headerEndRow + 1`）；所有读取链路（Excel / CSV / 流式 / 预览）均基于 `HeaderRange` 跳过表头与间隔行，仅从 `dataStartRow` 起采集数据。
- 保存/更新时 `DatasourceServer.validateExcelHeaderRanges` 校验：`headerStartRow ≤ headerEndRow`、`dataStartRow > headerEndRow`、表头跨度 ≤ `MAX_HEADER_ROW_SPAN`（20）。
- 前端 `ExcelDetail.vue` 增加“数据开始行”输入框与校验，并随表头范围一起提交/回显。
涉及模块：数据源解析（`ExcelUtils`）、数据源后端（`DatasourceServer`）、前端表单（`ExcelDetail.vue`）、SDK（`ExcelSheetData`）、国际化。
接口设计：见 [api.md](api.md)（本需求无新增接口，仅内部解析参数扩展）。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/datasource/provider/ExcelUtils.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
- `sdk/api/api-base/src/main/java/io/dataease/api/ds/vo/ExcelSheetData.java`
---
## 数据库设计
无数据库结构变更。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `ExcelSheet` 接口新增 `dataStartRow?`；`defaultSheetObj.dataStartRow = HEADER_MIN_ROW + 1`。
- `ensureSheetHeaderRange`：未设置或 ≤ headerEndRow 时修正为 `headerEndRow + 1`。
- `getHeaderRangeErrorMessage`：增加 `data_start_row_invalid`（数据开始行必须大于表头结束行）校验。
- `buildHeaderRangesPayload`：提交范围新增 `dataStartRow`。
- `handleHeaderRangeInput`：调整表头结束行/数据开始行时联动修正。
- 表单新增 `el-input-number` 绑定 `sheetObj.dataStartRow`（min 2，max 9999）。
- 国际化（FE-META）：新增 `data_start_row` / `data_start_row_invalid`。
---
## 后端设计
- `ExcelUtils`：
  - `HeaderRange` 新增 `dataStartRow` 字段与构造函数。
  - `resolveHeaderRange(ExcelSheetData)` / `resolveHeaderRange(JsonNode)`：解析 start/end/dataStartRow，校验跨度与 `dataStartRow > endRow`。
  - `skipCsvRows(reader, dataStartRow - 1)` 替换原 `skipCsvHeaderRows`。
  - `fetchExcelDataList` / `fetchExcelDataListStream` 改用 `HeaderRange`；`NoModelDataListener.setHeaderRange(start, end, dataStartRow)`，数据行过滤 `rowIndex + 1 >= dataStartRow`。
  - `fillMergedDataCells` 使用 `dataStartRow - 1`；CSV 预览阶段额外跳过 headerEndRow 与 dataStartRow 之间的间隔行。
- `DatasourceServer`：
  - `save` / `update` Excel 时调用新增 `validateExcelHeaderRanges(requestData)`。
  - `buildHeaderRangeMap` 重构为基于 `JsonNode`（支持 dataStartRow，`parseHeaderRangeMap` 增加 `failOnInvalidJson`）。
  - `normalizeExcelDeTableNames` 改为基于 `JsonNode` 直接把 `deTableName` 转大写（Oracle 场景）。
---
## 实现记录
commit `10500ee2`：
- `ExcelUtils.java`：`HeaderRange` 增加 `dataStartRow`；`resolveHeaderRange`（两重载）、`skipCsvRows`、数据行过滤、合并单元格数据区起点均纳入 dataStartRow。
- `DatasourceServer.java`：新增 `validateExcelHeaderRanges`；`buildHeaderRangeMap` 基于 JsonNode 重构并支持 dataStartRow。
- `ExcelDetail.vue`：新增数据开始行输入、校验、提交与联动修正。
- `ExcelSheetData.java`：新增 `dataStartRow` 字段。
- locales（en/tw/zh-CN）：新增 `data_start_row` / `data_start_row_invalid`。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 刘兴娟，测试完成日期 2026/3/24 16:30）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
