---
需求编号: R25102211
任务名称: 数据源列权限配置匹配修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2025/10/22
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-010
  - CHG-013
  - CHG-015
---
## 任务描述
数据源列权限配置没有匹配成功（配置的规则未正确命中表/列），需修复匹配逻辑。
## 背景
列权限按"表匹配规则（include/exclude 正则）+ Schema"生效。早期匹配仅按单一表名维度，未考虑 Schema 限定、大小写、限定/非限定表名差异，导致配置的规则命中失败。
## 目标
修复列权限表匹配规则，使其对 include/exclude 正则、Schema 限定、大小写均正确命中。
## 设计方案
- 匹配时同时用"限定表名（schema.table）"与"裸表名"进行正则比对。
- 规则编译支持大小写不敏感（`CASE_INSENSITIVE`）。
## 数据库设计
无数据库结构变更（列权限存于 `dataset_column_permissions` 等既有表）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/authDrShare.vue`
- 规则按 Schema 生效提示（约 529 行）："支持正则表达式，规则在当前选中的 Schema 下生效"。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/ColumnPermissionService.java`
- `compileTableRulePattern`（约 421 行）：`Pattern.compile(fullRule, Pattern.CASE_INSENSITIVE)`（约 427 行），支持大小写不敏感。
- 表匹配（约 401-418 行）：对 `qualifiedTable`（schema.table）与 `bareTable`（裸表名）分别 `pattern.matcher(...).matches()`，任一命中即加入 `matched`。
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
- `matchesTablePermissionRule`（约 669 行）：基于 include/exclude 规则与 `defaultSchema` 判定表是否命中；`matchesAnyRule`（约 683 行）对 `qualifiedTableName` 与 `rawTableName` 双重匹配；`cleanupColumnPermissionsForTableRuleChange`（约 634 行）在规则变更时清理失效的列权限。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前后端源码现状推断。
- 当前 `ColumnPermissionService` 与 `SysAuthDrShareServiceImpl` 的匹配已覆盖限定/裸表名 + 大小写不敏感，列权限配置未匹配成功的问题应在此处修复。
## 测试与验收
- 配置 include 正则（如 `user_.*`）并选择 Schema，确认对应表列权限生效。
- 大小写不同（如 `USER_.*` vs `user_.*`）也能正确匹配。
- 修改 include/exclude 后，失效的列权限被正确清理。
## Review记录:
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/ColumnPermissionService.java`
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
