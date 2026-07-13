---
需求编号: R25250805
任务名称: 数据源管理增加授权功能（含文件夹联结）
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 用户交互逻辑变更
优先级: 5
登记人: 罗春
登记日期: 2025/5/8 0:00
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
# R25250805 - 数据源管理增加授权功能（含文件夹联结）
## 任务描述
来自腾讯文档：数据源管理增加授权功能（包括文件夹：联结）。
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
为数据源（及文件夹）增加“授权管理”能力：可把数据源/文件夹的查看、管理、编辑等权限授予用户/部门/岗位/角色，并支持对数据源下的**表清单**做 include/exclude 控制与列权限。授权到文件夹时，权限通过**文件夹树联结**向下级数据源级联（删除文件夹授权会级联清理其下所有数据源的授权记录）。
涉及模块：授权后端（`SysAuthDrShareController` / `SysAuthDrShareServiceImpl` / `SysAuthDrShareMapper`）、授权前端（`authDrShare.vue` / `authDrShare.js`）、数据源管理入口（`datasource/index.vue` 授权按钮仅对 `datasourceAuth` 权限可见）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；含文件夹树级联 `collectAuthKeysByDatasourceTree` / `deleteAllDrAuthWithVisited` / `deleteChildrenDrAuth`）
- `core/core-backend/src/main/java/io/dataease/modify/domain/SysAuthDrShare.java`、`SysAuthDrShareRequest.java`（CHG-010）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；授权弹窗，含用户/部门/岗位/角色分页表、include/exclude 表、列权限）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；list/addPermAuth/deleteDrAuth/updateAllPerm/updateBatchAllPerm/updateEditPerm/updatePermTables/saveColumnPermissions 等）
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`share` 按钮 `v-hasPerm="['datasourceAuth']"`，约 2046 行）
---
## 数据库设计
授权主表 `sys_auth_dr_share`（CHG-010 相关，由 `SysAuthDrShareMapper.xml` 维护），记录 `dataResourceId`、授权对象类型/ID（`authObjType`/`authObjId`）、`authDetails`（权限位：如 1=管理）、`includeTables`/`excludeTables`、列权限等。文件夹授权通过 `dataResourceId` 树关系级联。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：授权弹窗，支持对用户/部门/岗位/角色分页选择并设定权限位；对数据源类型展示 include/exclude 表清单与列权限入口；通过 `resourceType` 区分 `datasource` / `folder`。
- `datasource/index.vue`：数据源/顶层文件夹显示“授权管理/表列授权”图标（`v-hasPerm="['datasourceAuth']"`）。
---
## 后端设计
- `SysAuthDrShareController`：统一前缀 `/system/authDrShare`，提供 list/listAll/delete/deptTree/allUserList/allDeptList/allPostList/allRoleList/addPermAuth/updatePermTables/updateAllPerm/updateBatchAllPerm/updateEditPerm/saveColumnPermissions。
- `SysAuthDrShareServiceImpl`：
  - `addPermAuth` / `insertPermAuth`：新增授权，含 `mergeCsvValues`（合并 include/exclude 表）、`mergeAuthDetails`（合并权限位）逻辑（约 479–528 行）。
  - 文件夹联结（级联）：`deleteAllDrAuth`（约 98 行）→ `collectAuthKeysByDatasourceTree`（约 1307 行）+ `deleteAllDrAuthWithVisited`；`deleteChildrenDrAuth` → `deleteChildrenDrAuthInternal`，确保删除文件夹授权时级联清理其下所有数据源授权。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `SysAuthDrShareController.java` / `SysAuthDrShareServiceImpl.java` / `SysAuthDrShare*.java` / `SysAuthDrShareMapper.xml`：授权后端（CHG-010）。
- `authDrShare.vue` / `authDrShare.js`：授权前端弹窗与 API（CHG-FE-001 / CHG-FE-002）。
- `datasource/index.vue`：授权入口按钮（CHG-FE-006）。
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
