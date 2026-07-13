---
需求编号: R25042402
任务名称: 数据集重命名不再误报字段为空
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/24 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-FE-005
---
# 数据集重命名不再误报字段为空
## 任务描述
对数据集/文件夹重命名时，提示"字段不能为空"而实际已填写名称，导致无法重命名。
## 背景
原重命名表单校验把"描述"或某些非必填字段误当作必填，未填时整体报"字段不能为空"，与用户只填名称的预期不符。
## 目标
重命名仅校验名称必填，其余字段（描述等）可选，不再误报"字段不能为空"。
## 设计方案
`DeResourceGroupOpt.vue` 的 `resourceFormRules` 仅对 `name` 设必填校验；重命名（`edit`/`rename`）模式提交时不因 description 为空而拦截。修复去掉对非名称字段的必填约束。
## 数据库设计
无。
## API设计
无新增或变更接口。复用重命名保存接口。
## 前端设计
- `DeResourceGroupOpt.vue`：`resourceFormRules`（约 217）仅校验 `name`；重命名提交忽略 description 为空。
## 后端设计
无源码改动（保存已支持 description 可空）。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `resourceFormRules` 仅校验 name 核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DeResourceGroupOpt.vue→CHG-FE-004、dataset/index.vue→CHG-FE-005。
## 测试与验收
- 仅填名称重命名 → 成功，不报"字段不能为空"。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
