---
需求编号: R25101107
任务名称: 数据集排序生效
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-005
---
# 数据集排序生效
## 任务描述
数据集树的排序功能（按时间/名称升序降序）不生效。
## 背景
原排序仅前端 `treeSort` 但状态未回写或未触发重渲染，导致切换排序方式后列表顺序不变。
## 目标
切换排序方式后，数据集树按所选规则（时间/名称，升/降）正确重排。
## 设计方案
`handleSortTypeChange(sortType)` / `sortTypeChange(sortType)`（约 189/195 行）调用 `treeSort(originResourceTree.value, sortType)` 重算 `state.datasetTree` 并保存 `state.curSortType`；`loadInit` 从 `wsCache('TreeSort-dataset')` 恢复历史排序。修复点在于保证排序结果写入响应式 `state.datasetTree` 并触发视图更新（含 `sortList` 四种：time_asc/time_desc/name_asc/name_desc）。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue`：`sortTypeChange` → `treeSort(...)` 重排 `state.datasetTree`；`sortTypeTip` 展示当前排序名；`loadInit` 恢复缓存排序。
## 后端设计
无源码改动。
## 实现记录
- 无 commit 可 `git show`。现有 `sortTypeChange`/`treeSort` 链路完整，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue → CHG-FE-005。
## 测试与验收
- 切换"时间升/降""名称升/降" → 数据集树顺序随之变化并持久化。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`sortTypeChange`/`treeSort`）
