---
需求编号: R260116009
任务名称: 工作台最近编辑时间默认倒序 + 数据集参数仅编辑生效预览不显日期
任务状态: 已投产
系统: BI
功能模块:
  - 工作台
  - 数据集
任务分类: bug
优先级: 5
登记人: 董婉晴 / 罗春
登记日期: 2026/1/16 0:00
开发跟进人: 刘兴娟 / 陈泽林
commit-id:
  - 9d1d43d4a
投产日期: 2026年2月5日
updated: 2026-07-13
关联Change:
  - CHG-026
  - CHG-FE-005
  - CHG-017
---
# 工作台最近编辑时间默认倒序 + 数据集参数仅编辑生效预览不显日期
> **说明**：腾讯文档中 `R260116009` 存在两条记录（同 ID、不同功能模块）。本 README 合并两条记录。
## 任务描述
1. **工作台**：工作台"最近编辑"时间默认按照最近编辑时间倒序排序。
2. **数据集**：在数据集编辑界面设置参数为"仅编辑时生效"后，数据集预览页面的参数设置中不应再显示日期参数。
## 背景
- 工作台最近使用列表需默认以"最近编辑时间"倒序呈现，便于用户快速定位最新资源。
- 数据集参数有"仅编辑时生效"语义，预览（查看）态不应暴露该参数（含日期类参数），避免查看态误操作/暴露。
## 目标
1. 工作台最近编辑列表默认倒序（最近编辑时间）。
2. 数据集参数设为"仅编辑时生效"时，预览页参数设置不显示该参数（含日期）。
## 设计方案
- **子任务①（工作台，commit `9d1d43d4a`）**：`ExtDataVisualizationMapper.xml` 工作台最近查询增加 `order by core_opt_recent.time desc`（非升序/空时默认倒序）。
- **子任务②（数据集，无 commit）**：数据集预览参数渲染据参数"生效范围"过滤，仅编辑生效的参数在预览（查看）态隐藏（含日期参数）；需在 `dataset/index.vue` 预览与 `DatasetDataManage`/`DatasetDataServer` 参数组装处核实（CHG-FE-005 / CHG-017）。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- 工作台：`ExtDataVisualizationMapper.xml`（CHG-026）排序修正。
- 数据集预览参数：`dataset/index.vue` 预览参数抽屉据参数生效范围过滤"仅编辑生效"项（CHG-FE-005）。
## 后端设计
- 工作台最近查询 Mapper（CHG-026）默认倒序。
- 数据集参数组装（`DatasetDataManage`/`DatasetDataServer`，CHG-017）据生效范围过滤。
## 实现记录
- commit `9d1d43d4a`（工作台页面最近编辑时间默认倒序显示）：`ExtDataVisualizationMapper.xml` +3（新增 `order by core_opt_recent.time desc` 分支），CHG-026。
- 数据集子任务：无 commit 可 `git show`（CSV 未记录）→ 标注"数据质量待核实"，依据数据集预览参数过滤逻辑核对。
## 测试与验收
- 工作台"最近编辑"默认按时间倒序展示。
- 数据集参数设为"仅编辑时生效"后，预览页参数设置不再显示该日期参数；编辑态仍可见。
## Review记录
（无）
## 参考资料
- 后端 Mapper：`core/core-backend/src/main/resources/mybatis/ExtDataVisualizationMapper.xml`（CHG-026）
- 前端：`core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）
