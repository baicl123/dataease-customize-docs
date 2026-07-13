---
需求编号: R25061603
任务名称: 数据源行列权限（行/列级授权能力）
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/6/16 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
  - CHG-010
  - CHG-013
  - CHG-015
---
# R25061603 - 数据源行列权限（行/列级授权能力）
## 任务描述
来自腾讯文档：行列权限（合规性与审计类需求，保障数据源按行/列维度细粒度授权）。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动，且任务描述仅“行列权限”四字较笼统。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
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
数据源授权能力按“行级 + 列级”两个维度提供细粒度权限控制：
- **行级（表规则）**：`authDrShare.vue` 授权列表中 `include` / `exclude` 两列（约 80、93 行，仅 `isDatasource` 显示），通过正则规则限定用户可查询的表集合（include 允许、exclude 排除，冲突时 exclude 优先）；批量配置区亦提供“配置表规则”入口（约 148、195 行）。
- **列级（列权限）**：`authDrShare.vue` 提供列权限配置（约 102 行“列权限配置列”、201–212 行批量列权限 radio、227 行批量列权限配置对话框），点击“配置列权限”打开 `openColumnPermissionDialog`（约 108 行）；后端由 `ColumnPermission` 领域对象与 `ColumnPermissionMapper` / `ColumnPermissionService`（CHG-013 / CHG-015）持久化列权限，并经由 `SysAuthDrShareServiceImpl`（CHG-010）在授权保存/清理时联动维护列权限记录（如 `cleanupColumnPermissionsForTableRuleChange`、`deleteColumns` 等）。
涉及模块：数据源授权对话框（前端）、数据源授权服务（后端）、列权限服务（后端）。
接口设计：。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；include/exclude 列、列权限配置入口与对话框）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；授权保存/清理联动列权限）
- `core/core-backend/src/main/java/io/dataease/modify/domain/ColumnPermission.java`、`.../mapper/ColumnPermissionMapper.java`、`.../service/impl/ColumnPermissionService.java`（CHG-013 / CHG-015；列权限持久化）
---
## 数据库设计
列权限相关表（基于源码检索推断，待核实）：`column_permission`（或类似命名，由 `ColumnPermission` 领域对象映射）；与 `sys_auth_dr_share` 通过 `data_resource_id` / 表授权 id 关联，`sys_auth_dr_share.column_ids` 记录该授权涉及的列权限 id 列表。
---
## API设计
。
---
## 前端设计
- `authDrShare.vue`：行级 include/exclude 表规则列 + 列级“列权限配置”入口与配置对话框，支持单用户与批量配置。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：授权保存（`addPermAuth` / `updatePermTables` 等）与表规则变更清理（`cleanupColumnPermissionsForTableRuleChange`）时联动维护列权限记录。
- `ColumnPermissionService` / `ColumnPermissionMapper`：列权限记录的增删查。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：行/列级授权 UI（CHG-FE-001）。
- `SysAuthDrShareServiceImpl.java` + `ColumnPermission*`（CHG-010 / CHG-013 / CHG-015）：行/列级授权后端落库与联动。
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
