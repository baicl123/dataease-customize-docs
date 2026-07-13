---
需求编号: R25091806
任务名称: 自定义SQL运行按钮防重复点击
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/18 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-007
---
# 自定义SQL运行按钮防重复点击
## 任务描述
数据集自定义 SQL 点击"运行"后，运行结果处一直转圈、按钮变灰且不可再次点击（异常时无反馈、无法重试）。
## 背景
原运行按钮在请求进行中没有 loading/禁用态，或异常时 loading 不复位，导致"转圈且按钮不可点"，用户无法重试或判断状态。
## 目标
运行 SQL 期间按钮显示 loading 并禁用，状态结束后恢复（成功/失败均可再次点击），并提供"运行中"文案与执行耗时。
## 设计方案
`AddSql.vue` 运行按钮（约 760 行）绑定 `:loading="dataPreviewLoading"` 与 `:disabled="dataPreviewLoading"`，文案随状态切换 `t('data_set.running')`/`t('data_set.run')`；执行耗时 `executionTime` 在完成后显示。运行方法 `getSQLPreview` 在 `finally` 中复位 `dataPreviewLoading`，保证无论成功失败按钮都可再次点击。
## 数据库设计
无。
## API设计
无新增或变更接口。复用预览接口。
## 前端设计
- `AddSql.vue`：运行按钮 `:loading`/`:disabled` = `dataPreviewLoading`；`getSQLPreview` 的 `finally` 复位 loading；展示 `executionTime`。
## 后端设计
无源码改动。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `AddSql.vue` 运行按钮 `:loading`/`:disabled` 绑定核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：AddSql.vue → CHG-FE-007。
## 测试与验收
- 点击运行 → 按钮 loading+禁用、显示"运行中"；结束（成功/失败）后恢复可点，并显示执行耗时。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/visualized/data/dataset/form/AddSql.vue`（运行按钮 760-784）
