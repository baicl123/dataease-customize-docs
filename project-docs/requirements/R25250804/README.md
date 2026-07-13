---
需求编号: R25250804
任务名称: 数据源管理放开编辑按钮权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 用户交互逻辑变更
优先级: 5
登记人: 罗春
登记日期: 2025/5/8 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-010
  - CHG-FE-001
  - CHG-FE-002
  - CHG-FE-006
  - CHG-FE-008
---
# R25250804 - 数据源管理放开编辑按钮权限
## 任务描述
来自腾讯文档：数据源管理放开编辑按钮权限（原只可创建人编辑）。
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
将数据源“编辑”能力从“仅创建人可编辑”放开为“具备 `datasourceEdit` 权限（或被授权管理权限）的用户可编辑”，并通过授权功能（`SysAuthDrShare`）的 `updateEditPerm` 将编辑/管理权限授予指定用户/部门/岗位。
涉及模块：数据源前端树/列表（`datasource/index.vue`）、数据源授权后端（`SysAuthDrShareServiceImpl` / `SysAuthDrShareController`）、授权前端（`authDrShare.vue` / `authDrShare.js`）、权限常量（`permission.ts`）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；编辑按钮可见性判断见约 2032 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`updateEditPerm` 见 804 行）
- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010；`/system/authDrShare/updateEditPerm`）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；授权弹窗中设置编辑/管理权限）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；`updateEditPerm` API）
- `core/core-frontend/src/permission.ts`（CHG-FE-008；`datasourceEdit` 权限常量）
---
## 数据库设计
授权记录落库于 `sys_auth_dr_share`（CHG-010 相关表，由 `SysAuthDrShareMapper.xml` 维护）。编辑/管理权限属 DataEase 资源级授权，不同步到 Excel 对应的 Oracle 存储（`updateEditPerm` 注释明确：`编辑/管理权限属于 DataEase 资源级授权，不同步到 Excel 对应的 Oracle 存储`）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：编辑按钮（`el-icon icon_edit_outlined`）可见性条件（约 2032 行）为
  `data.leaf && data.type !== 'Excel' && data.type !== 'superFolder' && (permissions 为空(管理员) || permissions.includes('datasourceEdit'))`。
  即放开为拥有 `datasourceEdit` 权限（含被授权管理权限）的用户可见；Excel 与 superFolder 节点仍禁用。
- `authDrShare.vue`：在授权弹窗中将“编辑/管理”权限授予用户/部门/岗位（经由 `updateEditPerm`）。
---
## 后端设计
- `SysAuthDrShareServiceImpl.updateEditPerm`（804 行）：先 `checkAdminCountBeforeUpdate` 防止更新后管理员数量为 0，再 `upsertPermAuthByMode(dataResourceId, sysAuthDrShare, "edit_perm")` 写入/更新编辑权限。
- `SysAuthDrShareController`：暴露 `POST /system/authDrShare/updateEditPerm`。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：编辑按钮 `datasourceEdit` 权限可见性（CHG-FE-006）。
- `SysAuthDrShareServiceImpl.java`：`updateEditPerm` / `checkAdminCountBeforeUpdate`（CHG-010）。
- `SysAuthDrShareController.java`：`/updateEditPerm` 端点（CHG-010）。
- `authDrShare.vue` / `authDrShare.js`：授权弹窗与 `updateEditPerm` API（CHG-FE-001 / CHG-FE-002）。
- `permission.ts`：`datasourceEdit` 常量（CHG-FE-008）。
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
