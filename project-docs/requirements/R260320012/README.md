---
需求编号: R260320012
任务名称: 数据集批量设置行列权限无效
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/3/23 0:00
开发跟进人: 陈泽林
commit-id: ['df3516b5']
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
# 数据集批量设置行列权限无效
## 任务描述
数据集批量设置行/列权限后不生效（保存到父级资源而非当前资源）。
## 背景
批量行权界面（`shareComponent.vue`）在确认批量配置时，直接把表格行 `ids.value` 作为 `sysAuthShare` 提交。表格行数据可能由"父级权限 + 当前资源覆盖"合并而来，其 `resourceId`/`resourceType` 仍是父级，导致批量配置被误写到父级资源，当前数据集的行列权限看起来"无效"。
## 目标
批量行权提交时，强制把每条记录的 `resourceId`/`resourceType` 改写为当前资源，确保权限落到正确的数据集。
## 设计方案
在批量确认提交前，新增 `buildBatchSysAuthSharePayload()`，将 `ids.value` 逐条映射为 `resourceId = props.resourceId`、`resourceType = props.resourceType` 的新对象，再传给 `updateBatchAuthShare`。
## 数据库设计
无。复用 `sys_auth` 既有表结构。
## API设计
无新增或变更接口。复用既有 `updateBatchAuthShare`（前端 `shareComponent.vue` → 后端批量授权保存）。
## 前端设计
- `core/core-frontend/src/components/modify/shareComponent.vue`：
  - 新增 `buildBatchSysAuthSharePayload()`（`resourceId: String(props.resourceId)`、`resourceType: props.resourceType`）。
  - `confirmBatchConfig`（约 2308 行）中，原 `sysAuthShare:ids.value` 改为 `sysAuthShare:buildBatchSysAuthShare()`，仅在 `authDetails!=""||expressionTree!=""||permissions!=""` 时提交（行为不变）。
## 后端设计
无改动。权限保存逻辑 `updateBatchAuthShare` 按传入 `sysAuthShare` 的 `resourceId` 落库，本修复确保传入的就是当前资源。
## 实现记录
- 验证 commit：`df3516b5`（"修复批量行列授权问题"，shareComponent.vue +15/-2）。
- CHG 关联：`shareComponent.vue` → CHG-FE-001。
## 测试与验收
- 对数据集批量配置行/列权限 → 保存后当前数据集权限生效，父级资源权限不被覆盖。
- 原有单条授权、查看权限等链路不受影响。
## Review记录
（无）
## 参考资料
- commit `df3516b5`：修复批量行列授权问题
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`
