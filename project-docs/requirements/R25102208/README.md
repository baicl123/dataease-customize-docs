---
需求编号: R25102208
任务名称: 移动数据集到顶层授权类型正确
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
  - CHG-018
  - CHG-009
---
# 移动数据集到顶层授权类型正确
## 任务描述
把数据集移动到顶层后，授权表（`sys_auth`）中该记录的"类型"被更新为 `folder`，导致后续权限校验失败（按 dataset 校验时查不到）。
## 背景
原 `moveDatasetTree` 在移动时，把 `sys_auth.resource_type`（或 `auth_obj_type` 相关字段）一并改写，且误将数据集（leaf）写成 `folder`，破坏"按 dataset 类型鉴权"的链路。
## 目标
移动数据集（含移到顶层）时，保持授权记录 `resource_type='dataset'`，不误改为 `folder`。
## 设计方案
`moveDatasetTree` 仅更新 `core_dataset_group.pid`；同步授权记录时保持 `resource_type` 与节点实际类型一致（数据集恒为 `dataset`，文件夹为 `folder`），不随"置顶"而改变类型。修复去掉"移动即改类型"的错误逻辑。
## 数据库设计
`sys_auth`：`resource_type` 随节点真实类型，数据集移动后仍为 `dataset`。
## API设计
无新增或变更接口。复用 `moveDatasetTree`。
## 前端设计
- `dataset/index.vue`：移动成功 `getData()` 刷新。
## 后端设计
- `DatasetTreeServer` `moveDatasetTree`：更新 pid，授权 `resource_type` 保持节点类型。
- `SysAuthShareService`：移动时维护授权记录类型正确。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有移动逻辑核对：移动应仅改 pid、保持资源类型，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、SysAuthShare*→CHG-009。
## 测试与验收
- 数据集移到顶层 → 授权记录 `resource_type` 仍为 `dataset`，权限校验正常。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`moveDatasetTree`）、`SysAuthShareService.java`
