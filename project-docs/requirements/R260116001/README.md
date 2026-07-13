---
需求编号: R260116001
任务名称: 数据源支持多 Schema 授权
任务状态: 已投产
系统: BI,admin
功能模块:
  - 数据源
  - 若依
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026/1/16
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
  - CHG-010
  - CHG-013
  - CHG-015
---
## 任务描述
数据源支持多个 Schema 授权：用户可在授权时选择具体 Schema，include/exclude 规则仅在该 Schema 下生效。
## 背景
早期数据源授权不区分 Schema，include/exclude 正则对所有表（跨 Schema）生效，无法精细控制"某个 Schema 下的某些表"。对多 Schema 数据库（如 Oracle 多用户）场景支持不足。
## 目标
在数据源授权对话框中引入 Schema 选择；表匹配规则按所选 Schema 限定生效。
## 设计方案
- 前端：授权对话框增加 Schema 下拉（`supportsSchema` 时显示），选择后规则加 `schema.` 前缀限定。
- 后端：列权限/表规则匹配按 `defaultSchema` 与所选 Schema 计算限定表名。
## 数据库设计
无新增表；列权限表（`dataset_column_permissions` 等）沿用既有 `datasource_id` / `table_auth_id` 结构，匹配维度由规则文本 + Schema 决定。
## API设计
无新增或变更的 HTTP 接口（复用数据源授权接口）。
## 前端设计
文件：`core/core-frontend/src/components/modify/authDrShare.vue`
- Schema 选择表单项（约 540-551 行）：`v-if="supportsSchema"` 显示；`el-select v-model="selectedSchema" @change="handleSchemaChange"`。
- 规则说明（约 528-533 行）："支持正则表达式，规则在当前选中的 Schema 下生效"；"Excel 类型数据源不区分 Schema，规则直接按表名匹配"。
- include/exclude 输入（约 553 行起）：通过 `openRuleEditor` 弹窗编辑，输入绑定 `includeInputRaw`，按 Schema 限定。
## 后端设计
文件：`core/core-backend/.../modify/service/impl/ColumnPermissionService.java` / `SysAuthDrShareServiceImpl.java`
- 表匹配在计算限定表名（`schema.table`）与裸表名两个维度进行（见 R25102211 的 `compileTableRulePattern` / `matchesAnyRule`），Schema 限定通过 `defaultSchema` 与所选 Schema 拼接实现。
- 规则变更时 `cleanupColumnPermissionsForTableRuleChange` 按新 Schema 上下文清理失效列权限。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `authDrShare.vue` 源码现状推断。
- 当前授权对话框已具备 `selectedSchema` / `handleSchemaChange` / `supportsSchema` 与"当前选中 Schema 下生效"的规则说明，多 Schema 授权应已落地。
## 测试与验收
- 选择某 Schema 后配置 include 正则，确认仅该 Schema 下表命中。
- 切换 Schema，规则提示与生效范围随 Schema 变化。
- 回归：单 Schema / Excel 数据源授权不受影响。
## Review记录:
## 参考资料
- 源码：`core/core-frontend/src/components/modify/authDrShare.vue`
- 源码：`core/core-backend/.../modify/service/impl/ColumnPermissionService.java`
