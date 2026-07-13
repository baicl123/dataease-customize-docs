---
需求编号: R260320008
任务名称: Excel合并列与多行表头解析
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/24 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2026年4月9日
commit-id:
  - 3ad38f1d
updated: 2026-07-10
关联Change:
  - CHG-020
  - CHG-024
  - CHG-FE-007
  - CHG-SDK-DS
---
# R260320008 - Excel合并列与多行表头解析
## 任务描述
来自腾讯文档：新增合并列的支持，以及支持手动指定解析多行拼接做表头。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：实际业务 Excel 表头常为多行（如“销售”占一行、“Q1”占一行），期望将同一列在多行中的文本拼接成一个字段名；同时表头区域可能存在横向合并单元格，需要正确填充。本需求支持手动指定表头行范围，并将多行表头按列拼接为单行字段名。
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
在 Excel 解析链路中引入“多行表头合并”能力：
- **按列拼接多行表头**：读取表头行范围内的每一行，对每一列把各行的非空值用 `_` 连接成最终字段名（如“销售”+“Q1” → “销售_Q1”）；某列在所有表头行均为空则抛错提示调整标题行范围。
- **合并单元格填充**：通过 EasyExcel `extraRead(CellExtraTypeEnum.MERGE)` 读取合并区域，在表头区填充合并单元格，使横向合并标题正确传播到每一列。
- **CSV 同样支持**：`buildMergedCsvHeader` 对 CSV 多行表头做同样的按列拼接。
- **预览唯一键**：`buildPreviewFieldKeys` 为预览 JSON 生成唯一字段键，避免重复字段名后写覆盖前写（重复追加 `_2`、`_3`…）。
- **前端手动指定**：`ExcelDetail.vue` 支持手动指定表头开始/结束行并“重新解析标题”（`reparse_header_rows`），`mergeReparsedSheets` 合并重解析结果。
涉及模块：数据源解析（`ExcelUtils`）、上传服务（`ChunkUploadServer`）、前端表单（`ExcelDetail.vue`）、SDK（`ExcelSheetData`）。
接口设计：见 [api.md](api.md)（本需求无新增接口，仅内部解析增强）。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/datasource/provider/ExcelUtils.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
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
- `ExcelDetail.vue`：支持手动指定表头开始/结束行（headerStartRow / headerEndRow），提供“重新解析标题”按钮（`reparse_header_rows`）；`mergeReparsedSheets` 合并重解析后的 sheet 结构。
- 用户调整标题行范围后前端先校验（`header_row_range_invalid` / `header_row_range_limit`），再触发重解析。
---
## 后端设计
- `ExcelUtils`：
  - `buildMergedHeader(listener, sheetName)`：按列遍历多行表头，将每列各表头行值用 `_` 拼接成字段名；记录 `headerKey` 与 `header`；空标题列抛错。
  - `buildMergedCsvHeader(headerRows)`：CSV 多行表头按列拼接。
  - `buildPreviewFieldKeys(fieldArray)`：生成唯一预览字段键（重复名追加序号）。
  - `fillMergedHeaderCells` / `fillMergedCells`：利用 MERGE 额外信息填充表头区合并单元格。
  - `parseExcel` / 流式读取处配置 `.extraRead(CellExtraTypeEnum.MERGE)`，并在表头解析后调用 `buildMergedHeader`。
- `ChunkUploadServer`：配合多行表头解析链路。
- `ExcelSheetData`（SDK-DS）：承载 `headerStartRow` / `headerEndRow` 等手动指定的表头范围。
---
## 实现记录
commit `3ad38f1d`：
- `ExcelUtils.java`：新增 `buildMergedHeader`、`buildMergedCsvHeader`、`buildPreviewFieldKeys`；新增合并单元格填充（`fillMergedHeaderCells` / `fillMergedCells`）；解析链路启用 MERGE 额外读取。
- `ChunkUploadServer.java`：配合多行表头解析。
- `ExcelDetail.vue`：表头行范围手动指定与“重新解析标题”。
- `ExcelSheetData.java`：承载表头行范围字段。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
