---
需求编号: R25101104
任务名称: 新建文件夹后授权提示无管理权限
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
  - CHG-FE-005
  - CHG-009
---
# 新建文件夹后授权提示无管理权限
## 任务描述
新建一个文件夹后，点击"授权"按钮提示"没有管理权限"，但创建者本应拥有该文件夹的管理权限。
## 背景
原新建文件夹流程未在授权表（`sys_auth`）中为创建者写入管理权限记录，导致 `share()` 用 `getAuth("dataset", id, 4)` 校验管理权限（authType=4）时返回 false，误报无管理权限。
## 目标
新建文件夹时为创建者写入管理权限，使创建者能正常打开授权面板。
## 设计方案
文件夹创建（`DatasetTreeServer` 创建 folder 节点）时，随节点创建在 `sys_auth` 写入一条创建者的管理权限（auth_obj_type='user'、auth_obj_id=创建者、auth_type=4）。前端 `share()` 仍用 `getAuth("dataset", id, 4)` 校验，此时返回 true 正常打开授权对话框。
## 数据库设计
`sys_auth`：文件夹创建时插入创建者管理权限记录（resource_type='folder' 或 'dataset' 视实现，auth_type=4）。
## API设计
无新增或变更接口。复用文件夹创建、授权查询接口。
## 前端设计
- `dataset/index.vue` `share()`（约 643 行）：先 `getAuth("dataset", data.id, 4)`，通过才打开 `shareDisplay`；`resourceType` 由 `data.leaf` 判定（约 662 行）。
## 后端设计
- `DatasetTreeServer` 创建文件夹时，除写入 `core_dataset_group`（node_type='folder'）外，为创建者写入 `sys_auth` 管理权限（与数据集创建保持一致）。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `share()` 逻辑核对：授权面板依赖 `getAuth` 管理权限，修复须在文件夹创建时补写创建者管理权限 → 标注"数据质量待核实"（精确改动文件未能从 commit 验证）。
- CHG 关联：dataset/index.vue→CHG-FE-005、SysAuthShare*→CHG-009。
## 测试与验收
- 新建文件夹 → 点击授权 → 正常打开授权对话框，不再提示"没有管理权限"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`share()` / `getAuth`）、`DatasetTreeServer`（文件夹创建写权限）
