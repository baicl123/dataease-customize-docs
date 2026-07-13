---
需求编号: R25101111
任务名称: 自建文件夹可删除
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
# 自建文件夹可删除
## 任务描述
自己创建的文件夹不能删除。
## 背景
原删除入口对文件夹节点不可用或权限校验过严，创建者无法删除自有文件夹。
## 目标
有管理/编辑权限的用户可删除对应文件夹（含子项影响提示）。
## 设计方案
`menuList` 含 `delete`(perm `datasetDelete`)；`handleDatasetTree` 先 `isCreator("dataset", data.id)` 校验，通过则进入删除分支：文件夹走 `getDatasetAuthStats(data.id)` 统计（授权人数/子数据集数/子文件夹数），结构化确认框（含"删除后将影响相关用户访问权限"警示）后 `delDatasetTree(data.id)`；数据集走 `perDelete` + 统计确认。修复使"自建文件夹删除"可用且提示完整。
## 数据库设计
`core_dataset_group`：删除文件夹节点（逻辑删除）；`sys_auth` 同步清理该资源授权记录。
## API设计
无新增或变更接口。复用 `delDatasetTree` / `getDatasetAuthStats` 接口。
## 前端设计
- `dataset/index.vue`：删除分支（约 805/939）含 `isCreator` 门控、文件夹 `getDatasetAuthStats` 统计确认、`delDatasetTree` 调用。
## 后端设计
- `DatasetTreeServer`/`DatasetDataServer`：`delDatasetTree` 逻辑删除节点并清理授权。
## 实现记录
- 无 commit 可 `git show`。现有 `handleDatasetTree` 门控 + 文件夹删除确认链路完整，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、DatasetTreeServer→CHG-018。
## 测试与验收
- 删除自己创建的文件夹 → 弹出含授权/子项统计的确认框，确认后删除成功。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（删除分支）、`core/core-backend/.../dataset/server/DatasetTreeServer.java`（`delDatasetTree`）
