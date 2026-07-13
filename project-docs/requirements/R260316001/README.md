---
需求编号: R260316001
任务名称: 新建excel数据源时在字段选择故意选择不正常的字段类型进行excel上传，会报错，虽然报错了,但是上传的excel表仍然留着
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/16 14:58
开发跟进人: 陈泽林
测试跟进人: 
commit-id: []
投产日期: 2026/4/9
updated: 2026-07-13
关联Change: []
---
## 任务描述
新建 Excel 数据源时，若在字段选择步骤故意选了不合理的字段类型再上传，系统报错；但报错后，本次上传已生成的 Excel 临时表/文件未被清理，仍残留在系统中，造成脏数据。
## 背景
Excel 数据源上传流程分「字段类型选择 → 上传建表」多步，某步失败（如类型不合法）时未做回滚，已创建的表/文件遗留，影响后续操作与存储。
## 目标
上传过程中任一步报错时，清理已创建的 Excel 表/文件，避免残留。
## 设计方案
在 Excel 上传建表流程中增加事务/异常回滚：捕获异常后删除已创建的 Excel 表（或临时文件），保证失败即无残留。
## 数据库设计
未识别结构变更（属上传流程清理逻辑）。
## API设计
数据质量待核实：未见新增接口证据，为上传流程容错调整，非独立端点。
## 前端设计
数据质量待核实：前端上传失败时提示正确，不展示半成品数据源；必要时配合清理。
## 后端设计
- 源码线索（已核实）：
  - `core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`（分片上传服务）
  - `core/core-backend/src/main/java/io/dataease/datasource/provider/ExcelUtils.java`（Excel 解析/建表工具）
  - `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`、`EngineServer.java`、`DatasourceDriverServer.java`（数据源保存/引擎）
- 推测在 Excel 上传建表（`ChunkUploadServer`/`ExcelUtils` 生成表）流程中，字段类型校验失败或后续步骤异常时，于 `catch` 中调用删表/删文件逻辑（如 `EngineServer` 删除已建 Excel 表），确保失败无残留。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（ChunkUploadServer/ExcelUtils）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-021（数据源上传/Excel 建表）/ CHG-020（EngineServer 表管理）。
## 测试与验收
- 故意选错字段类型上传 Excel，系统报错且提示清晰。
- 报错后系统无残留 Excel 表/文件（查询数据源列表与底层存储均无半成品）。
- 正常上传不受影响。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/server/ChunkUploadServer.java`、`provider/ExcelUtils.java`、`server/DatasourceServer.java`
