---
需求编号: R260429002
任务名称: Oracle 上传新增字段去掉前缀“__”
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026-04-29
开发跟进人: 陈泽林
测试跟进人: 
commit-id:
  - 2ab13523
投产日期: 2026-05-07
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-021a
---
# R260429002 - Oracle 上传新增字段去掉前缀“__”
## 任务描述
来自腾讯文档的任务描述（原文）：
> 新建表字段去掉__，在EXCEL上传的时候
补充理解：Oracle 上传场景在源表自动追加的两个系统字段（上传时间戳、上传人）原先以双下划线前缀命名（`__UPLOAD_TS`、`__UPLOAD_USERID`），业务新建表时这些前缀字段不够规范/直观。本需求将前缀去掉，改为 `UPLOAD_TS`、`UPLOAD_USERID`。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：feat：新功能（业务需求变更）
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
Oracle 上传会在目标表追加 `__UPLOAD_TS`（上传时间戳）与 `__UPLOAD_USERID`（上传人）两个系统字段，用于追踪数据来源。双下划线前缀在数据库对象命名中易与系统/保留语义混淆，业务侧希望去掉前缀，使字段名更干净。涉及字段常量定义、建表 SQL 模板、上传保留字段名集合三处需同步修改。
---
## 目标
- 将 Oracle 上传系统字段由 `__UPLOAD_TS` / `__UPLOAD_USERID` 重命名为 `UPLOAD_TS` / `UPLOAD_USERID`；
- 同步修改建表列定义、上传保留字段名常量，保证三处命名一致；
- 不改变字段语义与写入逻辑。
---
## 设计方案
- 后端三处常量/集合同步重命名：
  - `OracleEngineProvider.java`：`UPLOAD_TS_COLUMN` / `UPLOAD_USER_ID_COLUMN` 由 `__UPLOAD_TS`/`__UPLOAD_USERID` 改为 `UPLOAD_TS`/`UPLOAD_USERID`；
  - `OracleDatabaseUtils.java`：同上两常量；
  - `DatasourceServer.java`：`EXCEL_RESERVED_FIELD_NAMES` 集合由 `__UPLOAD_TS`/`__UPLOAD_USERID` 改为 `UPLOAD_TS`/`UPLOAD_USERID`。
- 涉及原版文件：`OracleEngineProvider.java`、`OracleDatabaseUtils.java`、`DatasourceServer.java`
---
## 数据库设计
无数据库结构变更。仅常量字符串重命名，不影响既有表结构（历史已上传表的列名仍为旧值，属历史数据，本需求不迁移历史列）。
---
## API设计
无新增或变更接口。
---
## 前端设计
无前端改动。
---
## 后端设计
- `core/core-backend/.../datasource/provider/OracleEngineProvider.java`
  - `UPLOAD_TS_COLUMN = "UPLOAD_TS"`、`UPLOAD_USER_ID_COLUMN = "UPLOAD_USERID"`（建表时据此追加 `NUMBER(19,0)` 与 `DATE` 列）。
- `core/core-backend/.../utils/OracleDatabaseUtils.java`
  - 同样两常量重命名，用于写值与解析。
- `core/core-backend/.../datasource/server/DatasourceServer.java`
  - `EXCEL_RESERVED_FIELD_NAMES = Set.of("UPLOAD_TS", "UPLOAD_USERID")`，用于上传字段保留名识别。
---
## 实现记录
commit `2ab13523`（oracle上传新增的两字段，去掉前面的__，作者 czl，+5/-5 行）：
- `core/core-backend/src/main/java/io/dataease/datasource/provider/OracleEngineProvider.java`
  - `UPLOAD_TS_COLUMN` / `UPLOAD_USER_ID_COLUMN` 去前缀。
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`
  - `EXCEL_RESERVED_FIELD_NAMES` 集合去前缀。
- `core/core-backend/src/main/java/io/dataease/utils/OracleDatabaseUtils.java`
  - 同上两常量去前缀。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：状态未单独记录
- UAT（L6）：状态未单独记录
- 验收要点：Oracle 上传新建表后，系统字段名为 `UPLOAD_TS` / `UPLOAD_USERID`（无前缀）；上传保留字段识别正常；建议核查历史已上传表是否需要数据/列名迁移（本需求未覆盖）。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-020（Oracle 上传工具类/Provider）、CHG-021a（DatasourceServer 上传保留字段）
---
