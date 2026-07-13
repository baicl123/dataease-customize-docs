---
需求编号: R260320015
任务名称: 支持文件夹导出SQL语句
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/26 15:45
开发跟进人: 陈泽林
commit-id: ['488c180f']
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-007a
  - CHG-009
  - CHG-002
  - CHG-FE-005
---
# 支持文件夹导出SQL语句
## 任务描述
支持把"文件夹"及其子树下的全部数据集，导出为可迁移的 SQL 文件（原先仅支持单个数据集导出）。
## 背景
数据集迁移导出（`downloadDataset`）只支持单个数据集。用户希望按文件夹维度整体迁移，包含文件夹内所有子文件夹与数据集。
## 目标
- 新增"迁移文件夹"入口（仅对 folder 节点显示）。
- 后端递归收集文件夹子树节点，逐数据集生成迁移 SQL，合并为一个 `.txt` 下载。
## 设计方案
后端在 `SysAuthShareService` 新增 `downloadDatasetFolder`，递归 `collectDatasetFolderNodes` 收集文件夹子树（文件夹节点 + 各数据集节点的 `core_dataset_group`/`core_dataset_table`/`core_dataset_table_field` 三张表 SQL），统一经 `writeDatasetDownloadResponse` 写出。同时把原单数据集导出重构为 `appendDatasetSql` + `writeDatasetDownloadResponse`，并修正响应头（`Content-Type: text/plain`、文件名带 `.txt`）。前端新增文件夹迁移按钮，复用 Blob 下载逻辑。
## 数据库设计
无新增表/字段。导出读取 `core_dataset_group`、`core_dataset_table`、`core_dataset_table_field` 既有表。
## API设计
详见 `api.md`（新增 `GET /userInfo/downloadDatasetFolder`）。
## 前端设计
- `core/core-frontend/src/modify/api/getUserInfo.ts`：新增 `downloadDatasetFolder`（→ `GET /userInfo/downloadDatasetFolder`，`responseType: 'blob'`）。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：
  - 新增 `triggerMigrationDownload(response)` 抽取 Blob 下载（从 `content-disposition` 解析文件名）。
  - 原 `exportDatasetInfo` 改为调用 `triggerMigrationDownload`；新增 `exportDatasetFolderInfo(id)` 调用 `downloadDatasetFolder`。
  - 右侧按钮区：用 `v-if="nodeInfo.nodeType!='folder'"` 控制"参数设置/迁移数据集/新建看板/新建大屏/导出数据集/编辑"等按钮仅对数据集显示；对 folder 节点显示"迁移文件夹"（`Migrationdatasetfolder`，受 `v-hasPerm="['datasetMigrate']"` 控制）。
  - 多语言：`en-US.ts`/`en.ts`/`tw.ts`/`zh-CN.ts` 新增 `Migrationdatasetfolder: '迁移文件夹'`。
## 后端设计
- `io.dataease.modify.controller.UserInfoController#downloadDatasetFolder`（`@GetMapping("downloadDatasetFolder")`、`@Log(MIGRATE)`）：调用 `sysAuthShareService.downloadDatasetFolder(id, response)`。
- `io.dataease.modify.service.impl.SysAuthShareService`：
  - `collectDatasetFolderNodes(folderId, nodes, visited)`：递归收集（文件夹先序，子节点按"非文件夹优先"排序避免父先于子）。
  - `appendDatasetSql(connection, result, datasetId)`：收集三张表的建表/数据 SQL。
  - `writeDatasetDownloadResponse(response, result, fileName)`：写临时 `.txt`（UTF-8）并流式输出，finally 删除临时文件。
  - `downloadDataset` 重构为调用上述两方法；`downloadDatasetFolder` 遍历子树节点分别 `appendDatasetSql` 后统一写出 `id + "_folder.txt"`。
## 实现记录
- 验证 commit：`488c180f`（"支持文件夹导出sql语句"，8 文件 +174/-50）。
- CHG 关联：UserInfoController.java→CHG-007a、SysAuthShareService.java→CHG-009、getUserInfo.ts→CHG-002、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 选中文件夹 → 迁移文件夹 → 下载 `.txt` 含该文件夹全部数据集的迁移 SQL。
- 单个数据集迁移入口与行为不变；响应头修正为 `text/plain`、文件名正确。
## Review记录
（无）
## 参考资料
- commit `488c180f`：支持文件夹导出sql语句
- 源码：`core/core-backend/.../modify/controller/UserInfoController.java`、`.../modify/service/impl/SysAuthShareService.java`、`core/core-frontend/src/modify/api/getUserInfo.ts`、`core/core-frontend/src/views/visualized/data/dataset/index.vue`
