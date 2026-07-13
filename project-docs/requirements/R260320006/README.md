---
需求编号: R260320006
任务名称: 列重名告警与表名校验增强
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/23 18:27
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - f0af49dd
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-007
  - CHG-FE-META
  - CHG-SDK-DS
---
# R260320006 - 列重名告警与表名校验增强
## 任务描述
来自腾讯文档：列重名会进行告警，新增校验表名功能。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：Excel 上传预览阶段，表头存在重复列名时原逻辑直接抛错阻断上传，用户体验差；同时 Excel 物理表名仅支持英文字母开头，不支持中文等业务常见命名。本需求将“列重名”降级为告警（不阻断预览），并放开表名命名规则支持中文，配合前端实时提示。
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
两处增强：
1. **列重名仅告警**：上传预览（`uploadChunkFile` / `handleExcelFileDataByEditType`）阶段不再因重复字段名抛错，改为调用 `logDuplicateExcelFieldWarnings` 记录 `sheet.duplicateFields` 并打 warning 日志；真正的强校验（重复则 `DEException`）下沉到保存/更新前的 `validateExcelFieldNames`。
2. **表名支持中文**：`EXCEL_TABLE_NAME_PATTERN` 由 `^[A-Za-z][A-Za-z0-9_]{0,63}$` 改为 `^[\\p{L}][\\p{L}\\p{N}_]{0,63}$`，首字符支持任意 Unicode 字母（含中文），后续字符支持字母/数字/下划线。
3. **表头行范围预览**：`/uploadChunkFile` 新增 `headerRanges` 参数，`resolvePreviewHeaderRanges(datasourceId, headerRanges)` 优先用前端传入的范围，编辑场景回查已存在数据源配置。
涉及模块：数据源后端（`DatasourceServer`）、前端表单（`ExcelDetail.vue`）、SDK（`ExcelSheetData`）、国际化（locales）。
接口设计：见 [api.md](api.md)。
涉及原版文件（侵入核心类）：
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
- `ExcelDetail.vue` 预览阶段展示重复字段告警（`duplicate_header_fields_warning`），不阻断用户继续调整标题行范围。
- 表名输入框在输入后触发表名校验提示（结合后端 `checkExcelTableName` / 命名正则）。
- 国际化（FE-META）：新增 `duplicate_header_fields_warning` 等键。
---
## 后端设计
- `DatasourceServer`：
  - 常量 `EXCEL_TABLE_NAME_PATTERN` 改为支持中文/Unicode 字母。
  - 新增 `validateExcelFieldNames(requestData)`：保存/更新前强校验每个 sheet 内字段名唯一（忽略大小写），重复则 `DEException(i18n_field_name_repeat + 重复字段)`。
  - 新增 `logDuplicateExcelFieldWarnings(excelFileData)`：预解析阶段仅记 warning 并设置 `sheet.duplicateFields`，不阻断。
  - `/uploadChunkFile` 新增 `headerRanges` 参数；新增 `resolvePreviewHeaderRanges(datasourceId, headerRanges)`。
  - `save` / `update` Excel 分支均调用 `validateExcelFieldNames`。
- `ExcelSheetData`（SDK-DS）：承载 `duplicateFields` 等预览结果字段。
---
## 实现记录
commit `f0af49dd`：
- `DatasourceServer.java`：
  - `EXCEL_TABLE_NAME_PATTERN` → `^[\\p{L}][\\p{L}\\p{N}_]{0,63}$`（支持中文表名）。
  - 新增 `validateExcelFieldNames`（保存前强校验重复字段）。
  - 新增 `logDuplicateExcelFieldWarnings`（预览阶段仅告警）。
  - `/uploadChunkFile` 增加 `headerRanges` 参数与 `resolvePreviewHeaderRanges`。
- `ExcelDetail.vue`：预览阶段渲染重复字段告警。
- `ExcelSheetData.java`：承载重复字段信息。
- locales（en-US/en/tw/zh-CN）：新增 `duplicate_header_fields_warning` 等键。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 刘兴娟，测试完成日期 2026/3/24 15:40）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
