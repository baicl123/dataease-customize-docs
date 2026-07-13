---
需求编号: R260320028
任务名称: Oracle 上传新增上传时间戳/上传人字段及表名规则
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026-03-31
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id: []
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-021a
---
# R260320028 - Oracle 上传新增上传时间戳/上传人字段及表名规则
> ⚠️ **数据质量待核实**：本需求的 CSV 登记 commit 为 `fd5fdbbb` 与 `708c3d66`，经 `git cat-file` 验证二者在当前仓库（`~/workspace/code/projects/v2`，dev-vs-v2.10.7 分支）均**不存在**，无法从 commit 取得原始改动。以下结论基于 CSV 任务描述 + 当前源码现状（`OracleEngineProvider`/`DatasourceServer`/`OracleDatabaseUtils`）推断，且已知该能力后续被 R260429002（去前缀 `__`）演进。请以实际代码与开发确认最终实现。
## 任务描述
来自腾讯文档的任务描述（原文）：
> 1、oracle侧保存时候会新增字段__upload_ts和__upload_userid，记录数据的上传时间戳和上传人
> 2、上传的表名默认为usr_工号_序号，表名的comment中存“文件名、工号、上传时间戳”
补充理解：Oracle 上传场景在目标表自动追加两个系统字段用于溯源（上传时间戳 `__upload_ts`、上传人 `__upload_userid`），并约定上传生成的表名默认规则为 `usr_工号_序号`，且表注释（comment）中记录文件名、工号、上传时间戳。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：feat：新功能
---
## 背景
> **说明（Agent）**：以下基于 CSV 描述与当前源码推断，供参考。
Oracle 上传需要追溯“谁、何时”上传了数据，并规范上传表的命名与注释，便于数据治理与责任定位。
---
## 目标（按 CSV 描述）
- Oracle 侧保存时自动追加 `__upload_ts`（上传时间戳）、`__upload_userid`（上传人）两个字段；
- 上传生成的表名默认 `usr_工号_序号`；
- 表 comment 记录“文件名、工号、上传时间戳”。
---
## 设计方案（基于源码现状推断）
> 因 commit 不可得，以下为对当前代码的静态推断，非原始设计文档。
- Oracle 上传时追加系统字段：当前 `OracleEngineProvider.java` 中 `UPLOAD_TS_COLUMN` / `UPLOAD_USER_ID_COLUMN` 在建表 SQL 模板追加为 `DATE` 与 `NUMBER(19,0)` 列（当前常量值已被 R260429002 演进为无前缀 `UPLOAD_TS`/`UPLOAD_USERID`，原始需求描述的前缀版 `__upload_ts`/`__upload_userid` 即其前身）。
- 上传类型标识：`DatasourceServer.java` 定义 `EXCEL_UPLOAD_TYPE = "ExcelUpload"`，并在上传分支（约 2578/2591/2685 行）按该类型走上传链路；表名与 comment 规则应位于上传建表逻辑中。
- 表名规则 `usr_工号_序号` 与 comment 内容（文件名/工号/时间戳）：在当前可访问代码中未直接检索到 `usr_` 字面量，推测位于上传建表的服务方法内，且原始实现已随后续提交演进，无法从丢失的 commit 还原。
---
## 数据库设计
- 上传目标表自动包含上传溯源字段（原始命名 `__upload_ts` / `__upload_userid`，现演进为 `UPLOAD_TS` / `UPLOAD_USERID`）；
- 表名与 comment 规则属运行期 DDL 生成逻辑，无独立迁移脚本（推测）。
---
## API设计
无新增或变更接口（推断）。上传仍走既有 Excel 上传链路。
---
## 前端设计
无明确前端改动（推断）。上传交互入口沿用既有 Excel 上传流程。
---
## 后端设计（基于源码现状）
- `core/core-backend/.../datasource/provider/OracleEngineProvider.java`
  - `UPLOAD_TS_COLUMN` / `UPLOAD_USER_ID_COLUMN`：建表时追加 `DATE` 与 `NUMBER(19,0)` 列，承载上传时间戳与上传人。
- `core/core-backend/.../datasource/server/DatasourceServer.java`
  - `EXCEL_UPLOAD_TYPE = "ExcelUpload"`：上传类型标识；上传分支据该类型路由到建表/写值逻辑。
- `core/core-backend/.../utils/OracleDatabaseUtils.java`
  - 参与 Oracle 上传表的写值与字段解析。
---
## 实现记录
- CSV 登记 commit：`fd5fdbbb`、`708c3d66` —— **均不在当前仓库，无法 git show 验证**。
- 当前源码现状对应（已演进）：
  - `OracleEngineProvider.java`：`UPLOAD_TS_COLUMN="UPLOAD_TS"`、`UPLOAD_USER_ID_COLUMN="UPLOAD_USERID"`（位于建表列定义，约 122–123 行）；
  - `DatasourceServer.java`：`EXCEL_UPLOAD_TYPE="ExcelUpload"` 及上传分支（约 2455/2578/2591/2685 行）。
- 表名规则 `usr_工号_序号` 与表 comment（文件名/工号/时间戳）的原始实现未能从可得代码中完整还原，需开发确认或补充 commit。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260401
- UAT（L6）：已完成（CSV L6验证状态=已完成）
- 验收要点（建议复核）：Oracle 上传后目标表含上传时间戳/上传人字段并正确写入；上传表名符合 `usr_工号_序号`；表 comment 含文件名/工号/时间戳。因 commit 丢失，建议以实际部署版本回归验证。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联需求：R260429002（本能力后续演进——去掉字段前缀 `__`）
- 关联 Change（推断）：CHG-020（Oracle 上传工具类/Provider）、CHG-021a（DatasourceServer 上传链路）
---
