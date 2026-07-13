# R260320021 API 设计

> 关闭远程excel（commit `2f24bfe3`）

## 接口变更说明

本需求为**纯前端**改动，未新增或变更任何后端接口。

### 相关前端逻辑

- 文件：`core/core-frontend/src/views/visualized/data/datasource/form/option.ts`
- 改动：`dsTypes` 列表中移除 `ExcelRemote`（远程 Excel）数据源类型条目（`type:'ExcelRemote', name: t('common.remote_excel'), catalog:'LOCAL'`），新建数据源时不再出现「远程 Excel」入口。

> 说明：既有 ExcelRemote 数据源记录后端仍可识别，本提交仅关闭前端新建入口。

