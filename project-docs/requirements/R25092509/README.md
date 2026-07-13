---
需求编号: R25092509
任务名称: 权限列表编号前增加授权维度类型列
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/25 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
---
# R25092509 - 权限列表编号前增加授权维度类型列
## 任务描述
来自腾讯文档：在权限管理页面的列表的编号前面加一列类型，用来标识该行是对哪个维度授权（用户/部门/岗位）。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
数据源授权对话框 `authDrShare.vue` 的权限列表（`el-table`，约 53 行）在首列“编号/选择列”之后、原“ID/用户名”列之前，新增“类型”列，用于标识该行授权对象维度（用户 / 部门 / 岗位）。
当前代码已体现该修复：列表第二列即为类型列（约 55–65 行，`<el-table-column :label="t('modify.type')" prop="authObjType">`），通过 `getTypeDisplayName(scope.row.authObjType)`（约 2848 行附近 switch 分支）将 `authObjType`（user/dept/post 等）映射为用户/部门/岗位等中文展示，`getTypeTagType` 控制标签样式（约 59 行）。首列 selection（约 54 行）之后即为该类型列，命名与位置符合需求。
涉及模块：数据源授权对话框（前端）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；类型列约 55–65 行、`getTypeDisplayName` 约 2848 行、`getTypeTagType` 约 59 行）
---
## 数据库设计
无数据库结构变更（待核实）；类型取自 `sys_auth_dr_share.auth_obj_type` 字段（user/dept/post/role）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：权限列表在编号前新增“类型”列，按 `authObjType` 展示用户/部门/岗位等授权维度。
---
## 后端设计
无后端改动（待核实，纯前端列表列展示）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：权限列表新增授权维度“类型”列（CHG-FE-001）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
