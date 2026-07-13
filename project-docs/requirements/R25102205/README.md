---
需求编号: R25102205
任务名称: 授权权限显示与实际一致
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
  - CHG-009
  - CHG-FE-005
---
# 授权权限显示与实际一致
## 任务描述
权限列表/统计表显示该用户有"管理权限"，但点击"授权"按钮却提示"没有管理权限"。
## 背景
权限展示（`getDatasetAuthStats` / 权限列表查询）统计的"管理权限"口径与 `share()` 实际校验（`getAuth("dataset", id, 4)`）口径不一致——例如展示层把"父级继承的管理权限"或"岗位/部门类授权"也算作管理，而 `getAuth` 按"用户直接管理授权"判定，导致显示与拦截矛盾。
## 目标
权限展示的管理权限与实际 `share()` 可打开授权面板的管理权限保持一致。
## 设计方案
统一管理权限判定：权限列表查询与 `getAuth("dataset", id, 4)` 共用同一 `sys_auth` 判定口径（auth_type=4 且 auth_obj 命中当前用户或其所属岗位/部门继承链路）。修复使展示的管理权限即为 `share()` 能通过的管理权限。
## 数据库设计
`sys_auth`：管理权限判定口径统一（auth_type=4）。
## API设计
无新增或变更接口。复用权限统计 / `getAuth` 接口。
## 前端设计
- `dataset/index.vue` `share()`：`getAuth("dataset", id, 4)` 为唯一管理权限闸门；权限展示与其一致。
## 后端设计
- `SysAuthShareServiceImpl`/`userMapper.selectAuth`：管理权限查询与展示统一口径。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `share()`=`getAuth(id,4)` 闸门核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：SysAuthShare*→CHG-009、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 权限列表显示用户有管理权限 → 点击授权可正常打开；显示无管理权限 → 点击授权提示一致。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`share()`）、`SysAuthShareServiceImpl.java`（`getAuth`）
