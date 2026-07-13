---
需求编号: R260123004
任务名称: 数据源支持多 Schema 表权限限制
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/1/26 17:10
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - 0b26b999
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-007b
  - CHG-017
  - CHG-018
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-001
  - CHG-FE-002
  - CHG-SQLLINEAGE
---
# R260123004 - 数据源支持多 Schema 表权限限制
## 任务描述
腾讯文档原始描述：
> 用户在数据源 include 和 exclude 输入框输入带空格的表名会对空格进行去除
**⚠️ 数据质量待核实（源码即真理）**：实际提交 `0b26b999`（提交主题「允许对多个 schema 进行数据库权限限制」）的改动范围远大于上述描述。经 `git show` 核实，本次提交对表权限（数据库权限）模块做了一次较大的重构，核心目标是**支持按 schema 维度进行表权限限制与字段查询**，而非仅处理表名空格。原始描述疑似仅记录了其中一个边角行为或部分测试场景。以下文档内容以源码为准。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
本次重构围绕「表名 = schema.table 的完全限定名」这一核心抽象展开，使表权限（include/exclude 规则）与字段查询都能跨多个 schema 工作。
总体设计：
- 新增结构化表名解析器 `TableUtils.QualifiedName` 与 `parseQualifiedName` / `renderQualifiedName`，将任意输入（裸表名、`schema.table`、带引号形式、`catalog.schema.table`）统一解析为结构化对象，并按方言渲染回带正确引号的完全限定名。
- 在 SQL 解析层（`AnalysisUtils`）引入 `getQualifiedTables(coreDatasource)`，对解析出的裸表名自动追加默认 schema，使权限校验基于 `schema.table` 形式；并提供 `resolveDefaultSchema` 按数据源类型推导默认 schema（MySQL 家族=database、PG=public、SQLServer=dbo、Oracle=username 等）。
- 表权限过滤（`DatasourceServer.getTables`）在 `needColumnValidation==1` 时，先从 include/exclude 规则中提取涉及的 schema 集合，逐 schema 拉取表清单并改写为 `schema.table` 后再做正则过滤；用户权限路径则同时对裸表名与 `schema.table` 两种形式做包含/排除匹配。
- 字段查询（`DatasourceServer.getTableField`）支持通过 schema 参数切换库（MySQL 家族切换 `dataBase`/`jdbcUrl`，其余类型切换 `schema` 字段），并新增 `/datasource/getTableFieldBySchema` 接口，接受 `schema.table` 自动解析。
- 前端列权限/表规则配置对接：列权限（authColumns）改为调用 schema 感知的字段接口，并修复「第三次勾选不全选列」的异步覆盖问题；表规则（authDrShare）新增 Schema 选择器与表清单点选 UI。
涉及原版文件（均侵入核心类）：
- `core/core-backend/.../dataset/manage/DatasetDataManage.java`
- `core/core-backend/.../dataset/manage/DatasetSQLManage.java`
- `core/core-backend/.../dataset/utils/TableUtils.java`（新增内部类）
- `core/core-backend/.../datasource/server/DatasourceServer.java`
- `core/core-backend/.../modify/service/impl/SysUserServiceImpl.java`
- `core/core-backend/.../modify/utils/AnalysisUtils.java`
- `core/core-frontend/src/api/dataset.ts`
- `core/core-frontend/src/components/modify/authColumns.vue`
- `core/core-frontend/src/components/modify/authDrShare.vue`
---
## 数据库设计
无数据库表结构变更，纯后端逻辑与前端交互改造。
---
## API设计
- 新增 `POST /datasource/getTableFieldBySchema`：请求体至少包含 `datasourceId` 与 `tableName`（可为 `schema.table` 形式），后端解析 schema 后复用 `getTableField` 返回字段列表。详见 [api.md](api.md)。
- 既有 `POST /datasetData/tableField`：行为增强，`getTableField` 内部已支持 `schema` 参数（用于多 schema 字段查询）。
- `POST /datasource/getSchemas`：原接口保留，按数据源类型适配返回 schema 列表。
---
## 前端设计
- `authColumns.vue`（列权限配置）：将 `getTableField` 调用改为 `getTableFieldBySchema`；重写 `handleTableCheck`，修复「第三次勾选时列未全选」的异步状态覆盖问题（命中缓存直接全选并 return，未命中再异步请求）。
- `authDrShare.vue`（表规则配置 / 数据源行列权限）：表规则编辑区重构为左右两栏——左侧为 Schema 下拉（仅 `supportsSchema` 时显示，可选 `default` 或具体 schema）+ 包含/排除规则输入框（支持双击打开弹窗编辑器）；右侧为表清单点选区，支持「点选即加入包含/排除」的交互。帮助文案区分「支持 schema」与「Excel 不区分 schema」两种场景。
---
## 后端设计
- **新增 `TableUtils.QualifiedName` 内部类**及 `parseQualifiedName` / `renderQualifiedName` / `stripQuotes` / `quoteSegment`：
  - `parseQualifiedName`：优先用 Calcite `SqlParser` 解析为 `SqlIdentifier.names`（支持引号/方括号），解析失败回退为按 `.` 简单拆分；按片段数判定 catalog/schema/table。
  - `renderQualifiedName`：按方言加引号——SQLServer/`mssql` 用 `[]`，PG/Redshift/Oracle/DB2 用 `""`，其余（MySQL 家族/ClickHouse/H2/Hive 等）用 `` ` ``。
- **`AnalysisUtils`**：
  - 新增 `getQualifiedTables(coreDatasource)`：遍历 `getTables()` 并用 `qualifyTableName` 追加默认 schema，保序去重返回。
  - 新增 `resolveDefaultSchema`：按类型推导默认 schema（MySQL 家族读 `dataBase`/`jdbcUrl` 路径段；PG→`public`；SQLServer→`schema` 或 `dbo`；Oracle→`username`；其他读通用 `schema`）。
  - 新增 `normalizeMapsWithSchema`：将确定/不确定列→表映射的键统一规范为 `schema.table`。
  - `getMirror()` 别名映射改为映射到完整表名（含 schema）。
  - `handleTableIdentifier` 收集 `fullTableName`（带 schema）而非裸表名。
- **`DatasetDataManage`**：DB 类型取字段时改用 `parseQualifiedName`/`renderQualifiedName` 构造 `SELECT * FROM <fqName> LIMIT 0 OFFSET 0`；当表名含 schema 时 `setTable(null)` 走 query 路径，避免 `INFORMATION_SCHEMA` 误判；预览 SQL 改用 `getQualifiedTables`。Hive 预览 SQL 改为 `SELECT * FROM (...) tmp LIMIT ...` 包装。
- **`DatasetSQLManage`**：表名收集改用 `getQualifiedTables`。
- **`DatasourceServer`**：
  - `getTables`（`needColumnValidation==1` 分支）：`parseSchemasFromPatterns` 从 include/exclude 提取 schema 集合 → 逐 schema 调 `getTablesBySchema` → 表名改写为 `schema.table` 合并 → 再做正则过滤。
  - 用户权限分支：将 include/exclude 拆分为「带 schema（含 `.`）」与「不带 schema」两类正则，分别对 `schema.table` 与裸表名做包含/排除匹配（`includeMatch`/`excludeMatch`）。
  - 新增 `parseSchemasFromPatterns` 辅助方法（仅取 `字母数字下划线` 且 `.` 不在首位的 schema 候选）。
  - `getTableField`：schema 参数处理区分 MySQL 家族（切换 `dataBase` 或改写 `jdbcUrl` 数据库段）与其他类型（覆盖 `schema` 字段）。
  - 新增 `getTableFieldBySchema` 接口，解析 `schema.table` 后委托 `getTableField`。
- **`SysUserServiceImpl.vertifyPermission`**：SQL 解析后表名收集由 `AnalysisUtils.getTables()` 改为 `AnalysisUtils.getQualifiedTables(coreDatasource)`，使列/表权限校验基于 `schema.table`。
---
## 实现记录
commit `0b26b999`（主题：允许对多个 schema 进行数据库权限限制，作者 czl，2026-01-23）：
- `dataset/utils/TableUtils.java`：新增 `QualifiedName` 内部类与 `parseQualifiedName`/`renderQualifiedName`/`stripQuotes`/`quoteSegment`。
- `dataset/manage/DatasetDataManage.java`：DB 类型字段查询改为结构化解析 + `setTable(null)` 走 query 路径；预览 SQL 用 `getQualifiedTables`；Hive 预览包装为子查询。
- `dataset/manage/DatasetSQLManage.java`：表名收集改用 `getQualifiedTables`。
- `datasource/server/DatasourceServer.java`：`getTables` 多 schema 合并过滤 + 用户权限 qualified/unqualified 双匹配；`getTableField` schema 切换（MySQL 家族切库）；新增 `getTableFieldBySchema` 与 `parseSchemasFromPatterns`。
- `modify/service/impl/SysUserServiceImpl.java`：`vertifyPermission` 用 `getQualifiedTables`。
- `modify/utils/AnalysisUtils.java`：新增 `getQualifiedTables`/`resolveDefaultSchema`/`normalizeMapsWithSchema`/`qualifyTableName`/`hasSchema`；别名映射与表收集改为完整表名。
- `core/core-frontend/src/api/dataset.ts`：新增 `getTableFieldBySchema`。
- `core/core-frontend/src/components/modify/authColumns.vue`：改用 `getTableFieldBySchema`；重写 `handleTableCheck` 修复异步覆盖。
- `core/core-frontend/src/components/modify/authDrShare.vue`：表规则编辑区增加 Schema 选择器 + 表清单点选 UI。
关键代码（表名结构化解析）：
```java
public static class QualifiedName {
    public String catalog;
    public String schema;
    public String table;
    public boolean quoted;
    public String raw;
}
// 方言引号：SQLServer->[]，PG/Oracle/DB2->""，其余->`
public static String renderQualifiedName(QualifiedName qn, String datasourceType) {
    if (StringUtils.isEmpty(qn.schema)) return quoteSegment(qn.table, type);
    return quoteSegment(qn.schema, type) + "." + quoteSegment(qn.table, type);
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 刘兴娟，测试状态 已完成，测试完成日期 2026/3/4 10:37。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-007b / CHG-017 / CHG-018 / CHG-021a~e / CHG-FE-001 / CHG-FE-002 / CHG-SQLLINEAGE
---
