---
需求编号: R25101103
任务名称: 新建文件夹增加描述填写框
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/3 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
---
# 新建文件夹增加描述填写框
## 任务描述
新建数据集文件夹时，表单缺少"描述"填写框，无法为文件夹补充说明。
## 背景
原文件夹新建表单仅有名称，没有描述字段，与数据集新建体验不一致。需补齐描述框。
## 目标
文件夹新建表单增加"描述"输入项，并随文件夹一并保存。
## 设计方案
复用通用文件夹表单组件 `DeResourceGroupOpt.vue`：表单 `resourceForm` 含 `description` 字段（约 52 行），新建初始化时清空（约 114 行），提交时 `description: resourceForm.description` 一并写入（约 293 行）。文件夹与数据集共用该描述字段。
## 数据库设计
无新增表/字段。`core_dataset_group` 已有 `description` 列，新建文件夹时写入。
## API设计
无新增或变更接口。复用文件夹创建保存接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`：`resourceForm.description`（约 52）、`createInit` 重置 `description=''`（约 114）、保存 `params.description = resourceForm.description`（约 293）。
## 后端设计
无源码改动（保存逻辑已支持 description）。
## 实现记录
- 无 commit 可 `git show`。现有 `DeResourceGroupOpt.vue` 表单已含 description 字段并在新建/保存时传递，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DeResourceGroupOpt.vue → CHG-FE-004。
## 测试与验收
- 新建文件夹 → 表单含"描述"框；填写后保存，文件夹信息面板可看到描述。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
