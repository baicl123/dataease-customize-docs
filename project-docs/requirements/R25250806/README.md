---
需求编号: R25250806
任务名称: 文件夹下资源移动识别为文件修复
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2025/12/8 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-005
  - CHG-018
---
# 文件夹下资源移动识别为文件修复
## 任务描述
数据集文件夹下的资源（数据集/子文件夹）在移动时，被错误识别为"文件（leaf）"，从而可被选中并移动，导致结构错乱。
## 背景
原树节点类型判定（`leaf` 标志）在数据加载/移动时对文件夹节点误判为文件，使文件夹被当作可移动文件处理，破坏目录层级。
## 目标
文件夹节点正确识别为 folder，移动/选择时按文件夹语义处理，不误当文件。
## 设计方案
树节点 `leaf`/`nodeType` 以 `core_dataset_group.node_type`（'folder'/'dataset'）为权威来源：folder 节点 `leaf=false`、可包含子项；移动时按 `nodeType` 走文件夹/数据集各自逻辑。修复移动场景下的类型误判，确保文件夹不被识别为文件。
## 数据库设计
`core_dataset_group`：`node_type` 为类型权威（folder/dataset）。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue`：移动/选择按 `nodeInfo.nodeType`/`leaf` 区分 folder 与 dataset；`resourceType` 由 `data.leaf` 判定（约 662 行）。
## 后端设计
- `DatasetTreeServer`：树加载按 `node_type` 输出 `leaf`，移动按 `nodeType` 处理。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `node_type` 驱动的 `leaf` 判定核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DatasetTreeServer→CHG-018。
## 测试与验收
- 文件夹下资源移动 → 按 folder/dataset 正确语义处理，目录层级不破坏。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`DatasetTreeServer.java`
