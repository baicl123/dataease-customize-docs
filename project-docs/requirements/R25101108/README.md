---
需求编号: R25101108
任务名称: 自建文件夹间可移动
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
  - CHG-018
---
# 自建文件夹间可移动
## 任务描述
自己创建的两个文件夹之间不能相互移动（移动被拦截或失败）。
## 背景
原移动逻辑对"源与目标均为自己创建的文件夹"场景处理异常（如权限校验误判或树刷新问题），导致无法在自建文件夹间移动数据集/子文件夹。
## 目标
允许在用户有权限的文件夹之间自由移动资源（含自建文件夹互移）。
## 设计方案
移动操作（`move_to`，perm `datasetMove`）经 `handleDatasetTree` 统一门控：`isCreator("dataset", data.id)` 校验源节点权限通过后进入 `moveDatasetTree` 流程。后端 `DatasetTreeServer` `moveDatasetTree` 更新 `core_dataset_group.pid` 完成移动，并同步维护 `sys_auth` 的 `resource_id`（保持与节点一致）。修复确保"自建文件夹互移"在权限判定与 pid 更新上均正确。
## 数据库设计
`core_dataset_group`：`pid` 更新为目标文件夹；`sys_auth.resource_id` 同步（移动后权限归属新父级链路）。
## API设计
无新增或变更接口。复用 `moveDatasetTree` 接口。
## 前端设计
- `dataset/index.vue`：`menuList` 含 `move_to`(perm `datasetMove`)；`handleDatasetTree` 先 `isCreator` 校验再走移动。
## 后端设计
- `DatasetTreeServer` `moveDatasetTree`：更新节点 `pid`，并维护关联授权记录。
## 实现记录
- 无 commit 可 `git show`。现有移动链路含 `isCreator` 门控 + `moveDatasetTree` 实现，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DatasetTreeServer→CHG-018。
## 测试与验收
- 在自建文件夹 A、B 之间移动数据集/子文件夹 → 移动成功，树正确刷新，权限正常。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`moveDatasetTree`）
