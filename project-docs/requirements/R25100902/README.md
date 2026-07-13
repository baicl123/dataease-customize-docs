---
需求编号: R25100902
任务名称: 数据源授权支持岗位类型表授权
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/9 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
  - CHG-010
---
# R25100902 - 数据源授权支持岗位类型表授权
## 任务描述
来自腾讯文档：数据源授权：对岗位类型进行表授权。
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
在数据源授权中，使“岗位（Post）”类型的授权对象也能进行**表级授权**（即配置 include/exclude 可见表范围），与用户/部门类型一致，支持按岗位维度控制可访问的数据表。
相关实现位于：
- `authDrShare.vue`（CHG-FE-001）：
  - 岗位标签页 `el-tab-pane name="post"`（约 342 行）展示岗位列表 `postAllList`，每行含基础权限 `authDetails` 下拉（约 367–374 行）。
  - 主权限列表 `permList` 在 `isDatasource` 时展示 include（约 80 行）/exclude（约 93 行）表规则列，岗位类型（`authObjType='post'`）行同样可配置表规则。
  - 批量授权 `confirmBatchConfig` 中按 `authObjType` 映射 `postId`（约 3897–3898 行），岗位类型纳入批量表授权范围。
- `SysAuthDrShareServiceImpl.java`（CHG-010）：`selectAuth` 等后端逻辑处理岗位类型授权对象的表授权持久化与查询。
实现方向：补齐岗位类型在表授权（include/exclude）链路上的支持，使其与用户/部门类型一致可配置可见表范围。
涉及模块：数据源授权——岗位类型表级授权（前端 + 后端）。
接口设计：。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；岗位标签页约 342–380 行、include/exclude 列约 80/93 行、批量映射 postId 约 3897 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；岗位类型授权处理 `selectAuth`）
---
## 数据库设计
无独立新增表（待核实）；岗位类型表授权沿用既有 `sys_auth_dr_share` / 表规则相关字段（include_tables、exclude_tables），按 `auth_obj_type='post'` 区分。
---
## API设计
。
---
## 前端设计
- `authDrShare.vue`：岗位标签页支持基础权限选择；主权限列表岗位类型行展示 include/exclude 表规则列；批量授权按 `authObjType='post'` 映射 `postId`。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：岗位类型授权对象的表规则（include/exclude）持久化与查询，与用户/部门类型统一处理。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`（CHG-FE-001）+ `SysAuthDrShareServiceImpl.java`（CHG-010）：岗位类型纳入数据源表授权范围，支持 include/exclude 表规则配置。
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
