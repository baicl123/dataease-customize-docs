# R260312002 API 设计

> Excel 替换强校验（表名/字段名/数量一致，不修改表结构）（commit `57640f6d`）

## 接口变更说明

本需求未新增接口路径，仅扩展既有 Excel 上传预览接口的请求参数并复用校验逻辑。

### 变更接口

#### Excel 上传预览（分片 / 合并后预览）

既有 Excel 上传预览链路（如前端 `previewChunkExcel` → 后端 `ChunkUploadServer.preview`）：

- 变更点：`ChunkUploadServer.preview` 新增 `Integer editType` 表单参数。解析本地 Excel 得到 `ExcelFileData` 后，若 `datasourceId` 与 `editType` 均非空，调用 `datasourceServer.normalizeExcelFileDataByEditType(datasourceId, previewData, editType)` 进行与「最终保存」一致的替换/追加校验，保证预览结构与可保存结构一致。

#### Excel 数据源保存 / 替换（如 /datasource/save）

- 变更点：`replace`（替换）模式下去掉「先删后建 Excel 表」逻辑（不再 `dropExcelTable` / `createExcelTable`），改走 `extractExcelData(requestDatasource, "all_scope")` + `innerEdit`；抽出公共方法 `normalizeExcelFileDataByEditType(datasourceId, excelFileData, editType)`（委托 `handleExcelFileDataByEditType`）统一替换/追加校验。

### 前端配合

- `ExcelDetail.vue`：上传预览请求（`uploadExcel` 各分支）追加 `previewForm.append('editType', String(props.param.editType ?? 0))`；新增 `isReplaceExisting` 计算属性（已存在 id 且 `editType===0`），替换已存在数据源时隐藏表名/字段名/数量/设主键等可编辑控件，强制结构一致、不可改字段。

