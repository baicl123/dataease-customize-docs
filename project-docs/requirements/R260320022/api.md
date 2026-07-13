# R260320022 API 设计

> 新建和替换和追加一致性操作，一起成功一起失败（commit `8eab9ab9`）

## 接口变更说明

本需求**未新增接口路径**，仅改变 Excel 数据源同步（`syncExcelData`）在「替换（replace）+ 前台同步」分支的执行策略，由逐 sheet 提交改为整文件原子提交。

### 变更行为（后端）

既有的 Excel 数据源保存 / 替换 / 追加入口（如 `/datasource/save` 带 `editType` / 同步触发 `DatasourceSyncManage.syncExcelData`）：

- 当 `!createMode && updateType == all_scope && taskId == null`（前台触发的整文件替换）时，改走 `replaceExcelTablesAtomically`：
  - 准备阶段：为每个 sheet 建 staging 表并导入数据（`prepareReplaceExcelTable`）。
  - 提交阶段：全部准备成功后统一切换正式表（`commitReplaceExcelTableAtomically`）。
  - 失败回滚：任一 sheet 切换失败则 `rollbackCommittedReplaceTables` 用 backup 表恢复已切换 sheet，并 `cleanupPreparedReplaceTables` 清理 staging/backup；全部成功才 `cleanupReplaceBackups` 删除备份表。
- 多 sheet 新建（`createMode`）失败时，新增 `cleanupCreatedExcelTables` 清理已成功创建的 sheet 物理表，保证整批原子可见。
- 任务日志（`CoreDatasourceTaskLog`）在原子流程中按 sheet 统一标记完成 / 失败。

### 受影响接口（行为增强，路径不变）

- Excel 数据源保存 / 替换 / 追加同步链路（前端 `saveExcelDs` / `saveExcelData` → 后端 `datasource/save` / `syncExcelData`）。
- 定时同步（`taskId != null`）路径保持原逐 sheet 记录日志、由任务侧汇总的行为，不受原子替换影响。

