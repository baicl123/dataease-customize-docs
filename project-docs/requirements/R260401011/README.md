---
需求编号: R260401011
任务名称: 数据源字段类型（长文本）页面显示不正确修复
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026-04-01
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - ab19dcf9
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-FE-006
---
# R260401011 - 数据源字段类型（长文本）页面显示不正确修复
## 任务描述
来自腾讯文档的任务描述（原文）：
> 数据源上传时修改字段类型，修改完的字段类型在页面显示不正确（此图中映射规则已经改为长文本，显示仍为文本）
补充理解：在数据源（含 Excel 上传）的字段列表 / 详情中，上传时已将某字段的类型改为“长文本”（映射规则已更新为 LONGTEXT），但页面字段类型列仍显示为“文本”，类型识别与展示不一致。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：fix：bug修复
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
`datasource/index.vue` 的字段类型列直接通过 `t(\`dataset.${fieldType[scope.row.deType]}\`)` 拼接展示，依赖 `deType` 推断显示名。长文本（CLOB / LONGTEXT / MEDIUMTEXT / NCLOB）在 `deType` 体系中可能未被正确映射，导致虽底层类型已为长文本，前端仍按普通文本渲染。
---
## 目标
- 在字段类型展示处识别长文本逻辑类型（CLOB / NCLOB / LONGTEXT / MEDIUMTEXT），统一显示为“长文本”（`dataset.longtext`）；
- 不改变底层存储与建表逻辑，仅修正前端展示。
---
## 设计方案
- 前端 `datasource/index.vue`：
  - 新增 `isLongTextField(row)`：将 `row.type` / `row.fieldType` 转大写后判断是否含 CLOB / NCLOB / LONGTEXT / MEDIUMTEXT；
  - 新增 `getDatasourceFieldTypeLabel(row)`：长文本返回 `t('dataset.longtext')`，否则沿用原 `fieldType[deType]` + 浮点后缀逻辑；
  - 字段类型列模板由内联拼接改为调用 `getDatasourceFieldTypeLabel(scope.row)`。
- 涉及原版文件：`core/core-frontend/src/views/visualized/data/datasource/index.vue`（既有文件）
---
## 数据库设计
无数据库变更。纯前端展示修正。
---
## API设计
无新增或变更接口。
---
## 前端设计
- `datasource/index.vue`
  - `isLongTextField`（约 257 行）：识别 CLOB/NCLOB/LONGTEXT/MEDIUMTEXT；
  - `getDatasourceFieldTypeLabel`（约 261 行）：长文本返回 `dataset.longtext`，否则原逻辑；
  - 字段类型 `<el-table-column>` 的 template（约 2735 行）由内联 `t(\`dataset.${fieldType[scope.row.deType]}\`)...` 改为 `{{ getDatasourceFieldTypeLabel(scope.row) }}`。
---
## 后端设计
无后端改动。
---
## 实现记录
commit `ab19dcf9`（长文本修复，作者 czl，+14/-4 行）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`
  - 新增 `isLongTextField` 与 `getDatasourceFieldTypeLabel` 两个函数（约 254–270 行）；
  - 字段类型列模板改为调用 `getDatasourceFieldTypeLabel`（约 2738 行），替换原先的内联类型拼接。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260401
- UAT（L6）：已完成
- 验收要点：上传一个含长文本字段的数据源，字段类型列正确显示“长文本”而非“文本”；普通文本/数值字段显示不受影响。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-006（datasource/index.vue）
---
