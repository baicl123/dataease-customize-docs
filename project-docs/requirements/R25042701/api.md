# R25042701 API 设计

> 重复字段名误报文件超100M（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。问题在前端 Excel 上传校验逻辑：将“重复字段名”错误与“文件大小超过 100M”错误区分，避免重复字段名时误报文件超限。

### 受影响链路（无接口变化）

- Excel 前端 `ExcelDetail.vue`（CHG-FE-007）：上传校验中对“重复字段名”与“文件大小超限”分别给出准确提示，互不串扰。需定位“100M/文件大小”与“重复字段名”两类分支并拆分提示。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`（CHG-FE-007）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
