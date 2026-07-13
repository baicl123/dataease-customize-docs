# R260320023 API 设计

> 保存失败的时候不清空显示的excel数据（commit `a9ae695e`）

## 接口变更说明

本需求为**纯前端**改动，未新增或变更任何后端接口。

### 相关前端逻辑

- 文件：`core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
- 改动：`saveExcelData` 用 `cloneDeep(table)` 得到独立请求体 `requestTable`，仅清空 `requestTable` 的 `sheets[].data` / `jsonArray` / `configuration` 后发送；原 `table`（界面展示用）保持不动。
- 效果：保存（新建/替换）失败时，界面仍保留用户已填的 Excel 数据，无需重新上传。

> 后端 Excel 保存 / 替换接口（如 `/datasource/save`）签名与行为不变，仅前端分离了请求体与展示体。

