---
需求编号: R25110604
任务名称: Excel 数据源改 H2 存储 + 批量权限去行列权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 仪表板
  - 数据大屏
任务分类: 合规性与审计 / bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/6 0:00
开发跟进人: 刘兴娟 / 陈泽林
commit-id:
  - 83d4864d
  - 93ddbedc
  - 2953715f
  - cbba058
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-020
  - CHG-021
  - CHG-FE-001
  - CHG-SHARE-PANEL
---
# Excel 数据源改 H2 存储 + 批量权限去行列权限
> **说明**：腾讯文档中 `R25110604` 存在两条记录（同 ID、同投产日期 2026/1/8），分别落在"数据源"与"仪表板,数据大屏"两个功能模块。本 README 合并两条记录，覆盖该需求编号下的两个子任务。
## 任务描述
1. **数据源**：现 EXCEL 类型的上传为"创建表"形式（落业务 MySQL），需更改——v2 的 Excel 数据源修改为 H2 数据库承载。
2. **仪表板/数据大屏**：仪表板、数据大屏的批量权限配置不应出现行/列权限配置项（仅数据集需要）。
## 背景
- Excel 数据源原先在业务 MySQL 中建表存储，随数据量与并发增加带来性能与耦合问题；改为嵌入式/TCPIP 的 H2 承载，解耦业务库。
- 批量权限配置（shareComponent 弹窗）原对"非文件夹"即展示行/列权限，但仪表板/数据大屏并无行列权限概念，需限定为数据集才展示。
## 目标
1. Excel 数据源读写由 MySQL 改为 H2，接口签名不变、对上层透明。
2. 批量权限配置中，行/列权限配置项仅在 `resourceType === 'dataset'` 时展示。
## 设计方案
- **子任务①（Excel→H2）**：引入 `H2DatabaseUtils` 直连 H2 执行 DDL/DML；`H2EngineProvider` 生成 H2 建表/查询 SQL；`DatasourceSyncManage.createExcelTable` 改为在 H2 建表并写入；`CalciteProvider`/`EngineManage`/`DatasourceServer` 适配 H2；`DatasourceConfiguration` 在 Calcite 下字段包裹符改为反引号；`application-standalone.yml` 增加 H2 连接配置。
- **子任务②（批量权限去行列）**：`shareComponent.vue` 行/列权限 `el-form-item` 的 `v-if` 由 `!isFolder` 改为 `props.resourceType === 'dataset'`。
## 数据库设计
无业务库 DDL；H2 表由代码运行时自动创建。配置片段见 [db.sql](db.sql)。
## API设计
接口签名未变（仅存储引擎与前端可见性变化）。详见 [api.md](api.md)。
## 前端设计
- `core/core-frontend/src/components/modify/shareComponent.vue`（约 396–417 行，commit `cbba058`）：行/列权限配置项 `v-if="props.resourceType === 'dataset'"`，仪表板/数据大屏批量配置不再展示行列权限（CHG-FE-001 / CHG-SHARE-PANEL）。
## 后端设计
- `DatasetDataManage.java` / `DatasetSQLManage.java`（commit `83d4864d`）：Excel 相关取数/SQL 适配 H2。
- `DatasourceSyncManage.java`（+184 行）：`createExcelTable` 改为 H2 建表写入。
- `EngineManage.java` / `H2EngineProvider.java` / `CalciteProvider.java` / `DatasourceServer.java`：H2 引擎与同步逻辑。
- 新增 `io.dataease.utils.H2DatabaseUtils`（+185 行）：H2 JDBC 工具。
- `DatasourceConfiguration.java`（commit `2953715f`）：Calcite 包裹符改反引号。
- `93ddbedc`：修复 Excel 类型问题与转义。
- CHG 关联：Excel H2 存储 → CHG-020 / CHG-021。
## 实现记录
- commit `83d4864d`（excel 改 H2 不使用 mysql）：9 文件，+565/-58。
- commit `93ddbedc`（修复 excel 类型问题以及转义）：`H2EngineProvider.java` +27/-9。
- commit `2953715f`（修改 h2 在 calcite 时的包裹符为 `）：`DatasourceConfiguration.java` +1/-1。
- commit `cbba058`（批量权限配置不应该有行列权限）：`shareComponent.vue` +2/-2（行列权限 `v-if` 改 `resourceType==='dataset'`）。
## 测试与验收
- 上传 Excel 数据源 → 数据落地 H2（非业务 MySQL），预览/同步正常。
- 对仪表板/数据大屏执行批量权限配置 → 不再出现行/列权限配置项；数据集批量配置仍正常展示。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/manage/DatasetDataManage.java`、`DatasourceSyncManage.java`、`H2EngineProvider.java`、`H2DatabaseUtils.java`
- 前端：`core/core-frontend/src/components/modify/shareComponent.vue`
- 配置：[db.sql](db.sql)、[api.md](api.md)
