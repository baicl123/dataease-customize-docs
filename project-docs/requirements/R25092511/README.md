---
需求编号: R25092511
任务名称: 查看权限文件夹禁止复制/移动/新建/删除/重命名
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/9/25 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-006
  - CHG-FE-004
  - CHG-010
---
# R25092511 - 查看权限文件夹禁止复制/移动/新建/删除/重命名
## 任务描述
来自腾讯文档：不能复制、移动到、新建到、删除、重命名只有查看权限的文件夹内。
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
对“只有查看权限”的文件夹，禁止在其内部进行复制、移动、新建、删除、重命名等写操作。实现依赖数据源权限校验 `getDSAuth(id, 1)`（管理权限）：
- `datasource/index.vue` 的 `handleDatasourceTree`（约 1189 行）在操作前调用 `getDSAuth(data.id, 1)`，无管理权限时提示“没有管理权限”并拦截（约 1192–1198 行）。
- `operation`（约 1200 行）对 `rename` 亦做 `getDSAuth` 校验（约 1201–1207 行，提示“非管理员没有重命名的权限”）。
- 资源树通用对话框 `DeResourceGroupOpt.vue`（CHG-FE-004）在执行写操作前同样依赖权限判断；后端 `SysAuthDrShareServiceImpl.selectAuth` / `getUserInfo` 接口（`/userInfo/dataSourceAuth`，CHG-010）返回该用户对资源的授权类型，供前端判定是否具备管理权限。
修复方向：对仅查看权限的文件夹，上述复制/移动/新建/删除/重命名入口在权限不足时被统一拦截。
涉及模块：资源树操作入口（前端）、数据源授权服务（后端）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`handleDatasourceTree` 约 1189 行、`operation` 约 1200 行、`getDSAuth` 校验约 1192/1202 行）
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`（CHG-FE-004；写操作权限判断）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`selectAuth` 授权查询）
---
## 数据库设计
无数据库结构变更（待核实）；依赖 `sys_auth_dr_share` 中 `auth_details`（管理/查看）判定。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue` / `DeResourceGroupOpt.vue`：复制/移动/新建/删除/重命名入口在操作前校验 `getDSAuth(id, 1)`，仅查看权限的文件夹被拦截并提示无管理权限。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：通过 `selectAuth(userId, resourceId, authType=1)` 返回用户对资源的授权类型，支撑前端权限判定。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue` + `DeResourceGroupOpt.vue`：查看权限文件夹写操作拦截（CHG-FE-006 / CHG-FE-004）。
- `SysAuthDrShareServiceImpl.java`：授权查询支撑（CHG-010）。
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
