---
需求编号: R260320014
任务名称: Excel自定义SQL查询不允许访问别的表
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/25 16:54
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id: ['f3b09d8d']
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-007b
---
# Excel自定义SQL查询不允许访问别的表
## 任务描述
Excel 数据源下的自定义 SQL 查询，不允许访问该 Excel 自身配置 sheet 以外的表。
## 背景
Excel 数据源不是真正的数据库，而是把上传的 Excel 文件映射为若干逻辑表（sheet）。原有的表权限校验（`vertifyPermission`）走通用 include/exclude 规则，对 Excel 这种"无真实库表"的场景无法约束，存在越权访问其它 sheet 的隐患。
## 目标
在执行表权限校验时，对 Excel 数据源先做"表是否属于该 Excel 自身 sheet 范围"的校验，命中后才继续走通用 include/exclude 规则。
## 设计方案
在 `SysUserServiceImpl.vertifyPermission` 中，当 `DataSourceId` 对应数据源类型为 `excel` 时，先调用新增的 `hasExcelScopedTablePermission(dataSourceId, tableName, defaultSchema)` 校验请求的表名是否在该 Excel 配置的 sheet（`deTableName`）列表中；不在范围内直接返回 `false`（无权限）。
## 数据库设计
无。读取数据源配置 `core_datasource.configuration`（JSON），解析 `List<ExcelSheetData>` 的 `deTableName`。
## API设计
无新增或变更接口。仅在校验链路 `vertifyPermission` 内部增加 Excel 范围判断，对外接口签名不变。
## 前端设计
无。
## 后端设计
- `io.dataease.modify.service.impl.SysUserServiceImpl`：
  - 新增 `hasExcelScopedTablePermission(Long dataSourceId, String tableName, String defaultSchema)`：取 `CoreDatasource`，非 excel 或配置为空返回 `false`；用 `normalizeExcelScopedTableName` 规范化表名（去引号、去默认 schema 前缀），与各 sheet 的 `deTableName`（去引号后）做大小写不敏感比较；表名仍带 schema 前缀时再取裸表名二次匹配。
  - 新增 `normalizeExcelScopedTableName(tableName, defaultSchema)`：去引号、trim，若以默认 schema 开头则去除前缀。
  - `vertifyPermission`：在通用 include/exclude 逻辑之前插入 Excel 范围校验（命中后仍继续通用规则，避免"表存在"被误判"有权限"）。
## 实现记录
- 验证 commit：`f3b09d8d`（"excel下的自定义sql查询不允许访问别的表"，SysUserServiceImpl.java +87）。
- CHG 关联：`SysUserServiceImpl.java` → CHG-007b。
## 测试与验收
- Excel 数据源自定义 SQL 仅能查到自身 sheet 表；引用其它 sheet/表名返回无权限。
- 非 Excel 数据源（MySQL/Oracle 等）行为不变。
## Review记录
（无）
## 参考资料
- commit `f3b09d8d`：excel下的自定义sql查询不允许访问别的表
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysUserServiceImpl.java`
