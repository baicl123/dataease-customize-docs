---
需求编号: R260320022
任务名称: 新建和替换和追加一致性操作，一起成功一起失败
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/30 15:26
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - 8eab9ab9
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R260320022 - 新建和替换和追加一致性操作，一起成功一起失败
## 任务描述
Excel 数据源的多 sheet「新建 / 替换 / 追加」操作，要求整文件原子：要么所有 sheet 一起成功，要么一起失败，不应出现部分 sheet 成功、部分失败的半成功状态。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在 `DatasourceSyncManage` 中把多 sheet 的「替换」与「新建」改为整文件原子操作：
1. **替换（replace）原子化**：新增 `replaceExcelTablesAtomically`，采用两阶段提交——
   - 准备阶段：对每个 sheet 调 `prepareReplaceExcelTable`，先清理旧 staging 表、确认 backup 表状态、建 staging 表并导入数据（`loadExcelDataToTable`）；任一步失败即抛异常。
   - 提交阶段：全部 sheet 准备成功后，才逐个 `commitReplaceExcelTableAtomically` 切换正式表（rename staging→正式，原正式→backup）。
   - 失败回滚：任一 sheet 切换失败，`rollbackCommittedReplaceTables` 把已切换的 sheet 用 backup 表恢复；`cleanupPreparedReplaceTables` 清理尚未切换的 staging/backup。
   - 全成功后 `cleanupReplaceBackups` 删除 backup 表。
2. **新建（create）原子化**：新增 `cleanupCreatedExcelTables`——多 sheet 新建时，若后续 sheet 失败，把前面已成功创建的 sheet 物理表一并 `dropExcelTableIfExists` 清理，避免半成功。
3. 新增内部类 `ExcelReplaceContext`（staging/backup 表名与各阶段状态标记），统一管理每个 sheet 的替换上下文与任务日志。
涉及原版文件：
- `core/core-backend/src/main/java/io/dataease/datasource/manage/DatasourceSyncManage.java`
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（仅注释微调）
---
## 数据库设计
无表结构变更；替换过程使用 staging（临时）表与 `bak_` 前缀备份表（物理表级，事务失败自动清理）。
---
## API设计
无新增/变更接口签名；`syncExcelData` 入口在「replace + 前台同步」分支改走 `replaceExcelTablesAtomically`。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更（行为一致性由后端保证）。
---
## 后端设计
- `DatasourceSyncManage.syncExcelData`：`if (!createMode && updateType == all_scope && taskId == null)` 分支改调 `replaceExcelTablesAtomically` 后 `return`。
- 新增私有方法：`cleanupCreatedExcelTables` / `replaceExcelTablesAtomically` / `prepareReplaceExcelTable` / `commitReplaceExcelTableAtomically` / `rollbackCommittedReplaceTables` / `cleanupPreparedReplaceTables` / `cleanupReplaceBackups` / `markReplaceTaskLogsAsError`。
- 新增内部类 `ExcelReplaceContext`（含 `stagingTableName = TableUtils.tmpName(tableName)`、`backupTableName = "bak_" + tableName"` 与各状态位）。
---
## 实现记录
commit `8eab9ab9`（主题：新建和替换和追加一致性操作，一起成功一起失败，作者 czl，2026-03-27）：
- `DatasourceSyncManage.java`：新增上述原子化方法与 `ExcelReplaceContext`（304 行新增 / 1 行删除）。
- `DatasourceServer.java`：仅一处注释微调（字段复用说明）。
关键代码（原子替换入口）：
```java
if (!createMode && updateType.equals(DatasourceServer.UpdateType.all_scope) && taskId == null) {
    replaceExcelTablesAtomically(coreDatasource, datasourceRequest, tables, taskId, scheduleType);
    return;
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-021a / CHG-021b / CHG-021c / CHG-021d / CHG-021e
---
