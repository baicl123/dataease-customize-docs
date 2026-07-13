---
需求编号: R25102106
任务名称: 点击数据集显示数据集信息
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 页面优化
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
# 点击数据集显示数据集信息
## 任务描述
点击左侧树中的数据集节点，右侧信息面板错误地显示为"文件夹信息"，应为数据集信息。
## 背景
原信息面板未严格按 `nodeInfo.nodeType` 区分渲染，选中数据集时误渲染了文件夹模板（或字段错乱），造成"点击数据集显示文件夹信息"的观感问题。
## 目标
选中数据集 → 右侧展示数据集信息（名称、描述、类型、数据源等）；选中文件夹 → 展示文件夹信息。两者互不串。
## 设计方案
信息面板（`info-method`，约 1866 行）以 `nodeInfo.nodeType` 为唯一依据渲染：数据集节点展示数据集专属字段（数据源、SQL、更新时间等），文件夹节点展示 `description` 等。修复确保点击数据集时回填正确的 `nodeType='dataset'` 与数据集字段，不再误用文件夹模板。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue`：选中节点回填 `nodeInfo.nodeType`（dataset/folder）与对应字段，`info-method` 面板按 `nodeType` 分支渲染（约 479 行 `nodeInfo.nodeType='dataset'`、2089 行展示 description）。
## 后端设计
无源码改动。
## 实现记录
- 无 commit 可 `git show`。现有 `info-method` 面板按 `nodeInfo.nodeType` 渲染，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：dataset/index.vue → CHG-FE-005。
## 测试与验收
- 点击数据集 → 右侧显示数据集信息；点击文件夹 → 显示文件夹信息。互不串。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（`info-method` 面板）
