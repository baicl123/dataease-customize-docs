---
需求编号: R25101109
任务名称: 自建文件夹可重命名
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
# 自建文件夹可重命名
## 任务描述
自己创建的文件夹不能重命名。
## 背景
原重命名入口对文件夹节点不可用或权限校验过严，导致创建者无法重命名自己的文件夹。
## 目标
有管理/编辑权限的用户可重命名对应文件夹。
## 设计方案
`menuList` 含 `rename`(perm `datasetRename`)；`handleDatasetTree` 在进入重命名前先 `isCreator("dataset", data.id)` 校验，通过则调用 `creatDsFolder.createInit('rename', data)` 打开重命名表单（`DeResourceGroupOpt.vue`，复用描述字段）。修复使"自建/有权限文件夹"重命名可用且回填原名称与描述。
## 数据库设计
`core_dataset_group`：`name`（及 `description`）随重命名更新。
## API设计
无新增或变更接口。复用文件夹重命名保存接口。
## 前端设计
- `dataset/index.vue`：`rename` 命令经 `handleDatasetTree` `isCreator` 校验 → `creatDsFolder.createInit('rename', …)`。
- `DeResourceGroupOpt.vue`：edit 模式回填 `name`/`description`。
## 后端设计
无源码改动（重命名保存已支持）。
## 实现记录
- 无 commit 可 `git show`。现有 `handleDatasetTree` 门控 + `DeResourceGroupOpt` 重命名链路完整，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DeResourceGroupOpt.vue→CHG-FE-004。
## 测试与验收
- 重命名自己创建的文件夹 → 表单打开并回填原名，保存后树更新。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
