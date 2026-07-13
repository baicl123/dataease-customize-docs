---
需求编号: R25101713
任务名称: 根目录文件夹移动到根目录不消失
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
# 根目录文件夹移动到根目录不消失
## 任务描述
把根目录下的文件夹再"移动到根目录"后，该文件夹在树中消失。
## 背景
移动到根目录时 `pid` 置 0，但前端树刷新或后端根级渲染对"已是根目录的文件夹再次置顶"处理异常，导致节点消失。
## 目标
根目录文件夹移动到根目录后，仍作为根级文件夹正常显示。
## 设计方案
`moveDatasetTree` 将节点 `pid` 置 0；移动成功后 `getData()` 重载树，根级渲染包含 `pid=0` 的文件夹。修复处理"根→根"移动（pid 仍为 0，不产生脏状态），刷新后节点保留。
## 数据库设计
`core_dataset_group`：移动后 `pid=0`、`node_type=folder`。
## API设计
无新增或变更接口。复用 `moveDatasetTree`。
## 前端设计
- `dataset/index.vue`：移动成功 `getData()` 刷新树，根级含 `pid=0` 文件夹。
## 后端设计
- `DatasetTreeServer` `moveDatasetTree`：`pid=0` 保持 folder 类型，避免脏数据。
## 实现记录
- 无 commit 可 `git show`。现有移动链路含 `getData()` 刷新与根级渲染，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DatasetTreeServer→CHG-018、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 根目录文件夹"移动到根目录" → 节点仍在树根显示，不消失。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`moveDatasetTree`）、`dataset/index.vue`
