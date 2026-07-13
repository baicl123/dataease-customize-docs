---
需求编号: R25102210
任务名称: 数据源表单校验描述优化
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/22
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
---
## 任务描述
数据源表单（新建/重命名/复制）的校验描述需要优化，使校验提示更准确、易懂。
## 背景
`DeResourceGroupOpt.vue` 是数据源/数据集等资源的统一表单弹窗。早期名称校验提示文案笼统，用户难以理解失败原因。
## 目标
优化表单名称等字段的校验规则与提示文案。
## 设计方案
完善 `DeResourceGroupOpt.vue` 的 `rules` 与 `nameValidator`，给出准确的重复/必填/格式提示。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
- 名称校验（约 83-85 行）：`nameValidator` 调用 `nameRepeat(value)`，重复时 `callback(new Error(t('visualization.name_repeat')))`。
- 表单规则（约 218-239 行）：`name` 字段 `required: true` 及 `validator: nameValidator`；相关字段 `required: true, trigger: 'blur'`。
- 描述字段：复制/重命名/新建时 `resourceForm.description` 重置（约 193-199 行）；重命名文件夹时回填描述（约 203-206 行）。
## 后端设计
无后端逻辑变更。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `DeResourceGroupOpt.vue` 源码现状推断。
- 当前表单已具备名称必填 + 重复校验 + 国际化提示，校验描述优化落在该 `rules`/`nameValidator` 体系。
## 测试与验收
- 新建/重命名数据源：名称为空或重复时给出明确提示。
- 复制数据源：描述正确重置，不产生脏数据。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
