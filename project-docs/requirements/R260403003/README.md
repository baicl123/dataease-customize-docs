---
需求编号: R260403003
任务名称: Excel 上传新增日期和时间类型
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026-04-08
开发跟进人: 陈泽林
测试跟进人: 
commit-id:
  - 123aa63f
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-FE-007
---
# R260403003 - Excel 上传新增日期和时间类型
## 任务描述
来自腾讯文档的任务描述（原文）：
> Excel上传新增日期和时间类型
补充理解：Excel / CSV 上传建表时，原先字段类型仅支持文本、整型、浮点、长文本，缺少“日期（DATE）”与“日期时间（DATETIME）”类型。本需求新增 DATE / DATETIME 两种时间类型，并在解析、建表、写值、回显全链路保持一致语义：DATE 仅保留年月日，DATETIME 保留到秒。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：feat：新功能
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
业务上传的 Excel 常含“日期”“时间”列，原先只能当作文本导入，丢失了时间语义，后续无法按日期筛选/排序。需要在导入链路中识别 Excel 的日期单元格，并映射为可落库的物理时间类型。
---
## 目标
- 前端字段类型下拉新增 DATE(1) / DATETIME(5) 选项，并正确回填与展示；
- 后端在解析阶段识别 Excel 数值日期（依赖单元格格式），按本地日期时间格式化，避免展示为 Excel 序列号；
- 建表阶段 H2 侧 DATE→`DATE`、DATETIME→`TIMESTAMP`；Oracle 侧统一 `DATE` 物理列但通过 `setDate`/`setTimestamp` 区分语义；
- 写值阶段 H2 / Oracle 工具类新增 DATE / TIMESTAMP 参数绑定与解析。
---
## 设计方案
- 后端 `ExcelUtils.java`
  - 新增常量 `EXCEL_DATE/EXCEL_DATETIME/EXCEL_LONGTEXT` 与 `EXCEL_DATE_FORMATTER/EXCEL_DATE_TIME_FORMATTER`；
  - `configureExcelFieldType(field)` 统一把原始 `fieldType` 映射为 `deType/deExtractType/type`（DATE 与 DATETIME 复用时间大类 `deType=1`，但 `type` 区分 `DATE`/`DATETIME`）；
  - 读取器启用 `.readDefaultReturn(ReadDefaultReturnEnum.READ_CELL_DATA)`，新增 `convertCellDataToString` / `isDateCell` / `formatExcelDateCell` / `extractRawCellDataMap`，按单元格格式识别日期数字并格式化为 `yyyy-MM-dd` 或 `yyyy-MM-dd HH:mm:ss`。
- 后端 `H2EngineProvider.java`：时间大类 `case 1` 由固定 `varchar(2048)` 改为 `resolveTimeColumnType`（DATE→`DATE`，DATETIME→`TIMESTAMP`）。
- 后端 `OracleEngineProvider.java`：时间大类 `case 1` 由 `TIMESTAMP` 改为 `DATE`（Oracle DATE 列即可存时分秒，由绑定方式区分）。
- 后端 `H2DatabaseUtils.java` / `OracleDatabaseUtils.java`：参数绑定新增 `DATE`/`*TIME*` 分支，新增 `parseSqlDate`/`parseSqlTimestamp`/`parseToLocalDate`/`parseToLocalDateTime`/`normalizeTemporalLiteral`，兼容斜杠日期、ISO `T` 分隔、小数秒裁剪。
- 前端 `ExcelDetail.vue`：`fieldType` 映射补充 `DATE:'time'`、`DATETIME:'time'`、`LONGTEXT:'text'`；`fieldTypeToStr` 增加 `1:'DATE'`、`5:'DATETIME'`；新增 `resolveExcelFieldTypeConfig` / `getExcelFieldOptionValue` / `excelFieldIconType`；`fieldOptions` 增加 DATE/DATETIME 选项；`generateColumns`/`syncFieldConfigToSheet`/`deExtractTypeChange` 改用新映射保证 DATE/DATETIME 细分语义不丢失。
- 涉及原版文件：`ExcelUtils.java`、`H2EngineProvider.java`、`OracleEngineProvider.java`、`H2DatabaseUtils.java`、`OracleDatabaseUtils.java`、`ExcelDetail.vue`
---
## 数据库设计
无数据库结构变更。H2 / Oracle 物理列类型在运行期按 `type` 动态决定（H2 的 DATE/TIMESTAMP、Oracle 的 DATE），未新增表/字段。
---
## API设计
无新增或变更接口。本需求为导入链路内部类型识别与写库逻辑增强。
---
## 前端设计
- `ExcelDetail.vue`
  - `fieldType`：`{ TEXT:'text', DATE:'time', DATETIME:'time', LONG:'value', DOUBLE:'value', LONGTEXT:'text' }`
  - `fieldTypeToStr`：`{0:'TEXT', 1:'DATE', 5:'DATETIME', 2:'LONG', 3:'DOUBLE', 4:'LONGTEXT'}`
  - `resolveExcelFieldTypeConfig(type)`：根据页面选项值返回 `{deType, deExtractType, fieldType}`，DATE→`{1,1,'DATE'}`、DATETIME→`{1,1,'DATETIME'}`、LONGTEXT→`{4,4,'LONGTEXT'}`；
  - `getExcelFieldOptionValue(field)`：按 `fieldType`（DATETIME→5，DATE→1）回填页面下拉值，避免都显示成同一时间类型；
  - `excelFieldIconType(type)`：DATE/DATETIME→`time`，LONG/DOUBLE→`value`，其余→`text`；
  - `fieldOptions` 增加 `{label:'DATE', value:1}`、`{label:'DATETIME', value:5}`；
  - `generateColumns` / `syncFieldConfigToSheet` / `deExtractTypeChange` 改用上述映射，确保 `row.type` 写入 `DATE`/`DATETIME`。
---
## 后端设计
- `ExcelUtils.java`：`configureExcelFieldType`、`convertCellDataToString`、`isDateCell`、`formatExcelDateCell`、`extractRawCellDataMap`，并在三处字段默认类型循环与三处 `EasyExcel.read` 启用 `READ_CELL_DATA`；
- `H2EngineProvider.java`：`resolveTimeColumnType`（DATE→DATE，DATETIME→TIMESTAMP）；
- `OracleEngineProvider.java`：时间列统一 `DATE`，由 `setDate`/`setTimestamp` 区分语义；
- `H2DatabaseUtils.java`：参数绑定 `DATE`/`*TIME*` 分支 + 解析工具方法；
- `OracleDatabaseUtils.java`：同上，参数绑定与解析保持一致。
---
## 实现记录
commit `123aa63f`（新增 date 和 datetime 类型，作者 czl，+579/-81 行）：
- `core/core-backend/.../datasource/provider/ExcelUtils.java`
  - 新增时间类型常量与 `configureExcelFieldType`；三处字段类型循环改用该方法；读取器启用 `READ_CELL_DATA`；新增 `convertCellDataToString`/`isDateCell`/`formatExcelDateCell`/`extractRawCellDataMap` 处理 Excel 数值日期。
- `core/core-backend/.../datasource/provider/H2EngineProvider.java`
  - `case 1` 改 `resolveTimeColumnType`（DATE→DATE，DATETIME→TIMESTAMP）。
- `core/core-backend/.../datasource/provider/OracleEngineProvider.java`
  - `case 1` 由 `TIMESTAMP` 改为 `DATE`。
- `core/core-backend/.../utils/H2DatabaseUtils.java`（+127 行）
  - 新增 DATE/TIMESTAMP 参数绑定与 `parseSqlDate`/`parseSqlTimestamp`/`parseToLocalDate`/`parseToLocalDateTime`/`normalizeTemporalLiteral`。
- `core/core-backend/.../utils/OracleDatabaseUtils.java`（+115 行）
  - 同上，Oracle 侧日期时间解析与绑定。
- `core/core-frontend/.../datasource/form/ExcelDetail.vue`（+148 行）
  - 字段类型映射、选项、回填与图标逻辑全面支持 DATE/DATETIME/LONGTEXT。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260408
- UAT（L6）：状态未单独记录
- 验收要点：上传含日期列的 Excel，字段类型可选 DATE/DATETIME；预览值显示为 `yyyy-MM-dd` 或 `yyyy-MM-dd HH:mm:ss`（非序列号）；H2 落库 DATE/TIMESTAMP 正确；Oracle 落库 DATE 且 DATETIME 保留到秒；再次打开页面类型回显不丢失细分语义。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-020（Excel/H2/Oracle 工具类与 Provider）、CHG-FE-007（ExcelDetail.vue）
---
