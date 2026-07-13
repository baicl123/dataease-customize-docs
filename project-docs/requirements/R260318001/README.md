---
需求编号: R260318001
任务名称: 后台编辑 Excel 数据源描述/重命名报错
任务状态: 已投产
系统: BI
功能模块: 若依,数据源
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/18 9:30
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年3月19日
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-020
---
# 后台编辑 Excel 数据源描述/重命名报错
## 任务描述
后台"资源管理"页面，在编辑 Excel 数据源时，给数据源添加描述或重命名，前后台该数据源会报错。
## 背景
Excel 数据源（H2 承载，CHG-020）在编辑保存描述/重命名时，前端 `DeResourceGroupOpt.vue`（CHG-FE-004）字段处理与后端 Excel 保存逻辑不兼容，导致保存报错（与 R260318001 早期批次同源，需确保 Excel 类型兼容描述/重命名）。
## 目标
后台编辑 Excel 数据源的描述与重命名可正常保存，不报错。
## 设计方案
- 前端 `DeResourceGroupOpt.vue`（CHG-FE-004）字段重置/校验兼容 Excel 类型（description/name 处理）。
- 后端 Excel 数据源保存对描述/重命名做兼容（不因 H2/Excel 类型抛错）。
## 数据库设计
无（字段更新兼容）。
## API设计
无新增或变更接口（修复保存兼容）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）Excel 类型描述/重命名字段处理修正。
## 后端设计
- Excel 数据源保存服务（CHG-020）兼容描述/重命名更新。
## 实现记录
- CSV 记录的 commit `282f2153` 在当前仓库不存在（`git cat-file` 返回 unknown revision）→ 无法 `git show` 验证，据 CSV 描述与 Excel 数据源编辑保存逻辑核对（关联 R260318001 早期批次"Excel 描述/重命名报错"修复）→ 标注"数据质量待核实"。
- CHG 关联：前端表单 → CHG-FE-004；后端 Excel → CHG-020。
## 测试与验收
- 后台编辑 Excel 数据源，修改描述与重命名并保存，操作成功且无报错。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004）
- 后端：Excel 数据源保存（CHG-020）
