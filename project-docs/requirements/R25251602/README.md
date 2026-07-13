---
需求编号: R25251602
任务名称: 数据源授权有提示表清单
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/5/16 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-010
  - CHG-FE-001
  - CHG-FE-002
---
# R25251602 - 数据源授权有提示表清单
## 任务描述
来自腾讯文档：数据源授权有提示表清单。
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
在数据源授权弹窗中，当授权对象为数据源类型时，展示该数据源的**表清单**（include/exclude 表），使授权人能直观地基于具体表做授权范围控制，并可通过 `updatePermTables` 更新表清单范围。
涉及模块：授权后端（`SysAuthDrShareServiceImpl` / `SysAuthDrShareController`）、授权前端（`authDrShare.vue` / `authDrShare.js`）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；数据源类型下渲染 `include` / `exclude` 表清单列，约 80、93 行）
- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010；`POST /system/authDrShare/updatePermTables`）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`addPermAuth` 中 `mergeCsvValues` 合并 include/exclude 表）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；`updatePermTables`）
---
## 数据库设计
授权记录 `sys_auth_dr_share` 含 `includeTables` / `excludeTables` 字段（CSV 表名列表），用于表级授权范围（CHG-010 相关表）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：在授权弹窗中，当 `isDatasource` 为 true 时展示 `include` / `exclude` 表清单列（`table-rule-cell`），提示并编辑数据源下的表授权范围；并提供列权限入口。
---
## 后端设计
- `SysAuthDrShareServiceImpl.addPermAuth`：`mergeCsvValues(existing.getIncludeTables(), share.getIncludeTables())` / `mergeCsvValues(existing.getExcludeTables(), share.getExcludeTables())` 合并表清单（约 526–527 行）。
- `SysAuthDrShareController.updatePermTables`：提供表清单更新接口。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：表清单 include/exclude 展示（CHG-FE-001）。
- `SysAuthDrShareController.java` / `SysAuthDrShareServiceImpl.java`：`updatePermTables` 与表清单合并（CHG-010）。
- `authDrShare.js`：`updatePermTables` API（CHG-FE-002）。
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
