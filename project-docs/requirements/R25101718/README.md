---
需求编号: R25101718
任务名称: 批量权限自定义条件可保存
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
  - CHG-009
---
# 批量权限自定义条件可保存
## 任务描述
数据集批量设置权限时，勾选的"自定义"（行权限条件/列权限）没有保存下来，保存后不生效。
## 背景
原批量确认（`confirmBatchConfig`）在组装 `updateBatchAuthShare` 入参时，未把用户在前端批量表单中设置的 `authDetails`（行/列权限类型）、`expressionTree`（行权限条件）、`permissions`（列权限）带到提交对象，导致后端只收到基础权限，行/列自定义条件丢失。
## 目标
批量权限的自定义行/列条件随保存生效。
## 设计方案
`shareComponent.vue` `confirmBatchConfig`（约 2308 行）按 `batchConfig` 组装提交体：当 `authDetails!="" || expressionTree!="" || permissions!=""` 时，调用 `updateBatchAuthShare({ sysAuthShare, authDetails, expressionTree, permissions })`。其中 `sysAuthShare` 经 `buildBatchSysAuthSharePayload()`（新增于 R260320012 修复）改写为当前资源，避免条件误存到父级。修复确保自定义条件字段进入提交体。
## 数据库设计
`sys_auth`：批量保存含行/列权限条件；`dataset_row_permissions`/`dataset_column_permissions` 按条件写入。
## API设计
无新增或变更接口。复用 `updateBatchAuthShare`（前端 `shareComponent.vue` → 后端批量授权保存），其入参含 `authDetails`/`expressionTree`/`permissions`。
## 前端设计
- `shareComponent.vue`：`confirmBatchConfig` 捕获批量表单的 `authDetails`/`expressionTree`/`permissions` 并传入 `updateBatchAuthShare`；`buildBatchSysAuthSharePayload()` 保证资源归属正确。
## 后端设计
- `updateBatchAuthShare` 按传入条件保存行/列权限（与单条授权同一逻辑）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与现有 `confirmBatchConfig` 组装逻辑（`updateBatchAuthShare({sysAuthShare, authDetails, expressionTree, permissions})`）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：shareComponent.vue→CHG-FE-001、SysAuthShare*→CHG-009。
## 测试与验收
- 批量设置行/列权限自定义条件 → 保存后该条件生效，刷新仍在。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`（`confirmBatchConfig`/`buildBatchSysAuthSharePayload`）
