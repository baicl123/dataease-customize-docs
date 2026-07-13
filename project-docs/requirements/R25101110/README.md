---
需求编号: R25101110
任务名称: 自建文件夹内可新建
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
  - CHG-FE-004
---
# 自建文件夹内可新建
## 任务描述
自己创建的文件夹内部，不能新建数据集/子文件夹。
## 背景
原在文件夹内新建时，目标目录权限校验误判，导致创建者也无法在自有文件夹内新建。
## 目标
有管理/编辑权限的文件夹内，可正常新建数据集与子文件夹。
## 设计方案
在文件夹节点内新建触发 `handleDatasetTree('dataset'|'folder', data)`；入口先 `isCreator("dataset", data.id)` 校验目标目录权限，通过后 `createDataset(data)`（新建数据集）或 `creatDsFolder.createInit('folder', data)`（新建子文件夹，写入 `pid=data.id`）。修复确保"自建文件夹内新建"权限校验通过。
## 数据库设计
`core_dataset_group`：新建节点 `pid` 指向该文件夹。
## API设计
无新增或变更接口。复用数据集/文件夹创建接口。
## 前端设计
- `dataset/index.vue`：`handleDatasetTree` 校验 `isCreator` 后分发 `createDataset` / `creatDsFolder.createInit`。
- `DeResourceGroupOpt.vue`：新建文件夹 `resourceForm.pid = data.id`（约 178/262）。
## 后端设计
无源码改动（创建已支持 pid）。
## 实现记录
- 无 commit 可 `git show`。现有 `handleDatasetTree` 门控 + 新建分发链路完整，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DeResourceGroupOpt.vue→CHG-FE-004。
## 测试与验收
- 在自己创建的文件夹内新建数据集/子文件夹 → 成功，节点出现在该文件夹下。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
