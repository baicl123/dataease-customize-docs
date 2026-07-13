---
需求编号: R260331001
任务名称: 行列权限配置修复与批量配置增强
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/31 16:00
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id: ['719df1db']
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
  - CHG-009
---
# 行列权限配置修复与批量配置增强
## 任务描述
1. 配置行列权限时可重复添加一个对象；添加完行/列权限后，对应状态高亮会"掉"。
2. 用户岗位在设置行列权限前存在，设置完行列权限后"没有了"。
## 背景
- 权限对象新增弹窗未做前端去重，同一对象可被多次添加。
- 权限列表的状态高亮依赖前端计算的"是否已有行/列权限"标记，但原查询未返回真实行/列权限状态，导致配置后高亮丢失。
- 岗位类对象（post）在查询 `selectAllPermListByQuery` 时未正确关联 `sys_user_post`/`sys_post`，岗位名称/岗位维度信息缺失。
## 目标
- 新增对象弹窗去重，已存在对象拦截。
- 权限列表查询返回真实的 `hasRowPermission`/`hasColumnPermission`，支撑高亮。
- 完善岗位对象的查询关联，保证岗位信息不丢失。
- 新增"批量配置权限对象"能力（对选中对象批量配置行/列权限）。
## 设计方案
- **前端去重**：`openPermissionTargetAdd` 中按唯一键查重，命中则 `ElMessage.warning('所选对象已存在，无需重复添加')`。
- **真实状态**：`SysAuthShareMapper.xml` 的 `selectAllPermListByQuery` 增加 `has_row_permission`/`has_column_permission` 两列（对 user/dept/post 三种 `auth_obj_type` 分别用 `EXISTS` 子查询 `dataset_row_permissions`/`dataset_column_permissions`），前端据此渲染高亮。
- **岗位关联**：同一查询在 user 分支通过 `sys_user_post sup1` + `sys_post sp1` 关联，返回 `post_id`/`post_name`（修复岗位丢失）。
- **批量配置对象**：`shareComponent.vue` 新增 `batchPermissionMode`（'resource' | 'permissionTarget'）、`permissionTargetSelectedRows`、`batchSelectionCount`、批量配置对话框标题动态化，支持对勾选的对象批量配置行/列权限（复用 `updateBatchAuthShare`）。
## 数据库设计
无新增表/字段。新增查询列读取既有 `dataset_row_permissions`/`dataset_column_permissions`。
## API设计
无新增或变更接口。复用既有 `updateBatchAuthShare` 与权限列表查询接口；仅 Mapper 查询结果集增加两列。
## 前端设计
- `core/core-frontend/src/components/modify/shareComponent.vue`：
  - 权限对象表格增加 `type="selection"` 列 + `handlePermissionTargetSelectionChange`。
  - 新增"批量权限配置"按钮（`:disabled="permissionTargetSelectedRows.length === 0"`）。
  - `openPermissionTargetAdd` 去重拦截；`openPermissionTargetBatchConfig` 置 `batchPermissionMode='permissionTarget'`。
  - 批量对话框标题/说明随 `batchPermissionMode`、`batchSelectionCount` 动态变化；基础权限配置项仅在 `batchPermissionMode==='resource' && isTopLevel` 显示。
## 后端设计
- `SysAuthShareMapper.xml#selectAllPermListByQuery`：
  - `resultMap SysAuthShare` 增加 `hasRowPermission`/`hasColumnPermission` 映射。
  - user/dept/post 三个 UNION 分支分别追加 `EXISTS(... dataset_row_permissions ...)`、`EXISTS(... dataset_column_permissions ...)` 计算列。
  - dept 分支去掉原 `where sd.status=0` 前的多余括号；user 分支新增 `sys_user_post sup1` + `sys_post sp1` 左连接，并修正 `dpName` 过滤包含 `sp1.post_name`。
## 实现记录
- 验证 commit：`719df1db`（"新增数据集行列权限的批量配置功能，修复行列权限能重新添加问题"，shareComponent.vue +322、SysAuthShareMapper.xml +49）。
- CHG 关联：`shareComponent.vue` → CHG-FE-001、`SysAuthShareMapper.xml` → CHG-009。
## 测试与验收
- 同一个对象无法重复添加到权限列表。
- 配置行/列权限后，列表对应状态高亮保持。
- 岗位类对象在权限列表中正常显示岗位信息。
- 勾选多个对象 → 批量配置行/列权限生效。
## Review记录
（无）
## 参考资料
- commit `719df1db`：新增数据集行列权限的批量配置功能，修复行列权限能重新添加问题
- 源码：`core/core-frontend/src/components/modify/shareComponent.vue`、`core/core-backend/src/main/resources/mybatis/SysAuthShareMapper.xml`
