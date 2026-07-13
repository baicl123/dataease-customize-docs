---
需求编号: R25101105
任务名称: 文件夹重命名增加描述框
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
# 文件夹重命名增加描述框
## 任务描述
重命名文件夹时，表单也应支持填写/修改"描述"（与新建文件夹一致）。
## 背景
原重命名表单仅有名称，描述不可编辑。需让重命名也能维护描述。
## 目标
文件夹重命名弹窗含"描述"输入项，并随重命名保存。
## 设计方案
`DeResourceGroupOpt.vue` 在 `rename`/`edit` 初始化时从后端加载现有描述到 `resourceForm.description`（约 206 行 `resourceForm.description = res.data.description`），保存时 `description: resourceForm.description` 提交（约 293 行）。名称与描述一同更新到 `core_dataset_group`。
## 数据库设计
无新增表/字段。`core_dataset_group.description` 随重命名更新。
## API设计
无新增或变更接口。复用文件夹重命名保存接口。
## 前端设计
- `DeResourceGroupOpt.vue`：`edit` 模式回填 `resourceForm.description`（约 206），保存传递 `description`（约 293）。
## 后端设计
无源码改动（保存已支持 description 更新）。
## 实现记录
- 无 commit 可 `git show`。现有 `DeResourceGroupOpt.vue` 在 edit 模式加载并提交 description，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：DeResourceGroupOpt.vue → CHG-FE-004。
## 测试与验收
- 重命名文件夹 → 表单含"描述"；修改后保存，信息面板描述同步更新。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`
