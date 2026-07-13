---
需求编号: R25101609
任务名称: 子文件夹移为独立文件夹后在树中可见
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
  - CHG-FE-005
---
# 子文件夹移为独立文件夹后在树中可见
## 任务描述
把子文件夹移动到顶层（成为独立文件夹）后，在左侧树中看不到该文件夹。
## 背景
移动后节点的 `pid` 置为 0，但前端树未刷新或后端未把"pid=0 且 node_type=folder"正确纳入根级渲染，导致该文件夹"消失"。
## 目标
子文件夹移动到顶层后，作为独立文件夹正常显示在树根。
## 设计方案
`moveDatasetTree` 将节点 `pid` 更新为 0（顶层）；移动成功后前端 `getData()` 重新加载树，根级渲染包含 `pid=0` 的文件夹节点。修复确保移动为顶层后树刷新且根级 folder 节点可见。
## 数据库设计
`core_dataset_group`：移动后 `pid=0`、`node_type` 保持 `folder`。
## API设计
无新增或变更接口。复用 `moveDatasetTree` 接口。
## 前端设计
- `dataset/index.vue`：移动成功后 `getData()` 刷新树，根级含 `pid=0` 文件夹。
## 后端设计
- `DatasetTreeServer` `moveDatasetTree`：更新 `pid=0`，保持 `node_type=folder`。
## 实现记录
- 无 commit 可 `git show`。现有移动链路含 `getData()` 刷新与 `pid=0` 顶层渲染，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 将子文件夹移动到顶层 → 树根出现该独立文件夹，可正常操作。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`moveDatasetTree`）、`dataset/index.vue`
