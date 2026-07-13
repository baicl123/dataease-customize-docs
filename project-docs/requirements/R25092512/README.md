---
需求编号: R25092512
任务名称: 查看权限文件夹下数据源禁止编辑与授权管理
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
  - CHG-FE-001
  - CHG-010
---
# R25092512 - 查看权限文件夹下数据源禁止编辑与授权管理
## 任务描述
来自腾讯文档：对只有查看权限的文件夹下的数据源，应不可以编辑和授权管理。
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
位于“仅查看权限”文件夹下的数据源，其编辑按钮与授权管理入口应被禁用。实现同样依赖 `getDSAuth(id, 1)` 管理权限校验：
- 编辑入口：`datasource/index.vue` 编辑按钮带权限控制（如 `datasourceEdit` 权限，约 2032 行附近），且 `operation` 中 `rename` 已做 `getDSAuth` 校验（约 1201–1207 行）；对仅查看权限的数据源，编辑/重命名被拦截。
- 授权入口：授权按钮带 `v-hasPerm="['datasourceAuth']"`（约 2046 行附近），且仅管理权限用户可进入授权对话框；`getDSAuth(id, 1)` 判定是否具备管理权限。
- 后端 `SysAuthDrShareServiceImpl.selectAuth`（CHG-010）返回授权类型，支撑前端判定。
修复方向：仅查看权限文件夹下的数据源，编辑与授权管理入口在权限不足时被禁用/拦截。
涉及模块：数据源详情区操作按钮（前端）、数据源授权对话框（前端）、授权服务（后端）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；编辑/授权按钮权限控制、rename 的 `getDSAuth` 校验约 1201 行）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；授权对话框管理权限判定）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`selectAuth` 授权查询）
---
## 数据库设计
无数据库结构变更（待核实）；依赖 `sys_auth_dr_share.auth_details` 判定。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：仅查看权限文件夹下的数据源，编辑/重命名经 `getDSAuth` 拦截；授权按钮 `v-hasPerm="['datasourceAuth']"` 且要求管理权限。
- `authDrShare.vue`：非管理权限不进入授权管理。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：`selectAuth` 返回用户对资源的授权类型，支撑前端权限判定。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue` + `authDrShare.vue`：查看权限文件夹下数据源编辑/授权入口禁用（CHG-FE-006 / CHG-FE-001）。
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
