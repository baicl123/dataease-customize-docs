---
需求编号: R25101602
任务名称: 新建数据大屏不应出现文件夹描述填写框
任务状态: 已投产
系统: BI
功能模块: 数据大屏
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/16 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-SHARE-PANEL
---
# 新建数据大屏不应出现文件夹描述填写框
## 任务描述
新建数据大屏的时候，出现了"文件夹描述"的填写框（不应出现，那是文件夹专属字段）。
## 背景
与 R25101702（仪表板文件夹描述应显示）互补：数据大屏（叶子资源）的新建/编辑表单误复用了文件夹的"描述"字段，导致数据大屏创建时出现本属于文件夹的"文件夹描述"框。需按资源类型区分表单字段。
## 目标
新建/编辑数据大屏（叶子）时不展示"文件夹描述"填写框；该框仅文件夹节点出现。
## 设计方案
在 `DeResourceGroupOpt.vue`（CHG-FE-004）等表单组件中，依据 `nodeType`/`resourceType` 控制"文件夹描述"字段可见性：仅 `nodeType==='folder'` 时展示，叶子（dashboard/dataV）隐藏。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）：`optInit` 按 `nodeType` 决定"文件夹描述"字段显隐；数据大屏（leaf）隐藏该框。
- 与 `DeResourceTree.vue` 新建入口（`addOperation`/`createNewObject`，CHG-SHARE-PANEL）配合，确保叶子资源走不含文件夹描述分支。
## 后端设计
- 资源创建接口据 `nodeType` 处理 `description` 字段（文件夹才有描述语义）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceGroupOpt` 字段显隐逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：文件夹操作弹窗 → CHG-FE-004；前端树 → CHG-SHARE-PANEL。
## 测试与验收
- 新建数据大屏，确认弹窗不含"文件夹描述"框；新建文件夹时仍显示该框。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）
