---
需求编号: R260317003
任务名称: L6 Excel 上传 Oracle 报错修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 白春礼
登记日期: 2026/3/17
开发跟进人: 陈泽林
测试跟进人: 白春礼
commit-id: []
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-021
---
## 任务描述
L6 环境 Excel 上传 Oracle 报错：第一次上传报错（图1），第二次上传也报错（图2）。需定位并修复 Oracle 存储下的 Excel 上传异常。
## 背景
Oracle 作为 Excel 落库引擎时，上传链路在 L6 环境出现两次不同的报错，说明建表/写入或字段类型映射在 Oracle 下存在兼容问题（可能与上游 `R260429002` 的 Oracle 上传字段去 `__` 前缀、`R260403003` 的日期类型处理相关）。
## 目标
修复 Oracle 存储下 Excel 上传的报错，使首次与二次上传均成功。
## 设计方案
排查 Oracle 引擎的 Excel 建表/写入路径（字段名规范化、类型映射、路由解析），修复导致报错的兼容点。
## 数据库设计
无新增表（沿用 `core_excel_storage_route` 路由，见 R260210001）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端交互变更。
## 后端设计
相关文件（基于同源改动推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/provider/ExcelUtils.java`：Excel 引擎工具，字段/类型处理。
- `core/core-backend/src/main/java/io/dataease/datasource/provider/OracleEngineProvider`（若依 CHG-020 范围）：Oracle 建表/写入。
- `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`：上传主流程，`resolveStorageType` 判定 Oracle（约 420-422 行）。
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对具体改动行；以上基于 Oracle Excel 上传链路与关联需求（R260429002 去 `__` 前缀、R260403003 日期类型）推断。具体报错栈与修复点需以实际改动为准。
## 实现记录
- 本需求与 R260429002（Oracle 上传字段去 `__` 前缀）、R260403003（Excel 日期类型 DATE/DATETIME 全链路）同源，均属 Oracle 存储 Excel 的兼容修复。
- 因无可验证 commit，标注"数据质量待核实"。
## 测试与验收
- L6 环境：Oracle 存储 Excel，第一次上传成功，第二次（覆盖/更新）上传也成功。
- 回归：H2 存储 Excel 上传、预览、编辑正常。
## Review记录:
## 参考资料
- 关联需求：R260429002、R260403003
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/provider/ExcelUtils.java`
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`
