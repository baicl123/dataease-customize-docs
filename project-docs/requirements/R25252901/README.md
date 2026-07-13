---
需求编号: R25252901
任务名称: 数据集下载限制十万条
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/12/29 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-005
  - CHG-028
---
# 数据集下载限制十万条
## 任务描述
当前版本数据集下载（导出）最多支持返回 10 万条数据，需明确落地该限制。
## 背景
大数据量下载会拖垮服务，需对单次下载行数设上限（10 万），并对用户透明。
## 目标
数据集下载/导出单次最多 10 万条，超限按策略处理（截断/提示），保证服务稳定。
## 设计方案
- 前端 `dataset/index.vue`：`limit` 默认 `t('data_set.ten_wan')`（十万），`table.value.row = 100000`（约 529 行）作为导出行数上限；`exportLimit()`（约 1129）从后端拉取实际限制值覆盖默认。
- 后端"导出中心"按该上限生成数据（超过则截断到上限行），保证单次下载不超过 10 万条。`exportLimit()` 接口返回后端配置的上限。
## 数据库设计
无。
## API设计
- `exportLimit()`：获取后端导出行数上限（前端 `dataset/index.vue` 调用，复用导出限制查询接口）。
## 前端设计
- `dataset/index.vue`：`limit` 默认十万、`table.value.row=100000`、`exportLimit()` 拉取真实上限。
## 后端设计
- 导出中心：按 `exportLimit` 上限生成下载数据，超限截断。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `table.value.row=100000` + `exportLimit()` 核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue→CHG-FE-005、ExportCenterManage→CHG-028。
## 测试与验收
- 导出超过 10 万行数据集 → 实际下载不超过 10 万条（截断/提示）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`limit`/`exportLimit`/`table.value.row=100000`）、`ExportCenterManage.java`
