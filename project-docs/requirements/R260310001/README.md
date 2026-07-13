---
需求编号: R260310001
任务名称: Excel 上传后 Oracle 表缓存刷新
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 可用性优化
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/10
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id: []
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-020
---
## 任务描述
上传 Excel 后，在 Oracle 数据库看不到该 Excel 表，应是缓存问题：每次新创建表都应默认刷新一下缓存，不需要用户等待或点击某个按钮才刷新。
## 背景
Excel 上传并在 Oracle 建表后，前端/元数据层仍使用旧的表清单缓存，导致新建的 Oracle 表不可见，需等待或手动刷新才出现。
## 目标
在建表成功后默认刷新数据源表元数据缓存，使新建的 Excel（Oracle）表立即可见。
## 设计方案
上传建表流程在 `createTable` 成功后，主动触发该数据源的表元数据缓存刷新（reload / evict），无需用户操作。
## 数据库设计
无数据库结构变更（仅缓存行为变化）。
## API设计
无新增或变更的 HTTP 接口（刷新为内部动作）。
## 前端设计
无前端交互变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`（上传建表主流程）
- 建表：`h2Engine.createTableSql(...)`（约 310 行）生成 SQL 后执行建表；`excelStorageRouteManage.resolveStorageType(datasourceId)`（约 420-422 行）决定 Oracle/H2 表名策略。
- 缓存刷新：建表成功后应调用数据源表元数据缓存的刷新/失效（如 `DatasourceServer` 的 reload / cache evict）。
> 数据质量待核实：CSV 记录的 commit `b4237886` 在 `~/workspace/code/projects/v2` 仓库中不存在（`git cat-file` 返回非 commit 对象），无法 `git show` 核对具体改动行；以上基于当前上传建表流程（`ChunkUploadServer` / `ExcelStorageRouteManage`）与需求描述推断，具体"刷新缓存"调用点需以实际改动为准。
## 实现记录
- 需求本质：建表后默认刷新缓存。当前上传链路已具备 `resolveStorageType` + `createTableSql` 的建表能力，缓存刷新应作为建表成功后的固定后置动作补齐。
- 因 commit 不可验证，相关 hunk 无法逐行核对，标注"数据质量待核实"。
## 测试与验收
- 上传 Excel（Oracle 存储）并建表后，立即在 Oracle / 数据源表清单中可见新表，无需等待或手动刷新。
- 回归：H2 存储 Excel、已有表编辑不受影响。
## Review记录:
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/manage/ExcelStorageRouteManage.java`
