---
需求编号: R25251604
任务名称: Excel数据源替换/追加数据仅管理权限可操作
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 用户交互逻辑变更
优先级: 5
登记人: 罗春
登记日期: 2025/5/16 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-010
  - CHG-FE-001
  - CHG-FE-002
  - CHG-FE-008
---
# R25251604 - Excel数据源替换/追加数据仅管理权限可操作
## 任务描述
来自腾讯文档：Excel类型数据源的“替换数据”和“追加数据”只有有管理权限的人才可以操作。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
备注（CSV）：需优化，现为上传文件后才会提示无权限，后需要优化为点击按钮时就提示权限。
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
对 Excel 类型数据源的“替换数据（editType=0）”与“追加数据（editType=1）”操作增加**管理权限**前置校验：操作前调用 `getDSAuth(datasourceId, 1)` 查询当前用户是否对该数据源拥有管理权限（authType=1），无权限则拦截并提示“没有管理权限”。
涉及模块：数据源前端（`datasource/index.vue`）、用户信息/鉴权后端（`UserInfoController.dataSourceAuth` → `SysAuthDrShareServiceImpl.selectAuth`）、授权权限体系（`permission.ts`）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`uploadExcel` 约 1538–1544 行调用 `getDSAuth(nodeInfo.id, 1)` 校验管理权限）
- `core/core-frontend/src/modify/api/getUserInfo.ts`（`getDSAuth` 定义，请求 `userInfo/dataSourceAuth`）
- `core/core-backend/src/main/java/io/dataease/modify/controller/UserInfoController.java`（CHG-010 相关；`GET userInfo/dataSourceAuth` 约 76 行 → `SysAuthDrShareServiceImpl.selectAuth(userId, resourceId, authType)`）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`selectAuth` 权限判定）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002；授权 API 同源）
- `core/core-frontend/src/permission.ts`（CHG-FE-008；权限常量）
---
## 数据库设计
无新增表；权限判定依赖 `sys_auth_dr_share`（CHG-010 相关表）中该数据源的管理权限记录。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue` 的 `uploadExcel(editType)`：先 `const result = await getDSAuth(nodeInfo.id.toString(), 1)`；若 `!result.data` 则 `ElMessage.error('没有管理权限')` 并 `return`，否则继续选择文件并走分片上传（`uploadExcelByChunk`，`editType` 透传为替换/追加模式）。Excel 编辑入口（editType 0/1）因此仅管理权限用户可用。
---
## 后端设计
- `UserInfoController.dataSourceAuth`（约 76 行）：`return SysAuthDrShareServiceImpl.selectAuth(AuthUtils.getUser().getUserId(), resourceId, authType)`，`authType=1` 表示管理权限。
- `SysAuthDrShareServiceImpl.selectAuth`：根据 userId + resourceId + authType 判定是否拥有对应权限位。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：`uploadExcel` 管理权限校验（CHG-FE-006）。
- `getUserInfo.ts`：`getDSAuth`（CHG-FE-002 同源）。
- `UserInfoController.java` / `SysAuthDrShareServiceImpl.java`：`dataSourceAuth` / `selectAuth`（CHG-010）。
- `permission.ts`：权限常量（CHG-FE-008）。
> 备注（CSV）：当前实现为上传前即校验（`uploadExcel` 首行即 `getDSAuth`），若实际存在“上传后才提示”的另一路径，需后续优化为点击按钮即提示（待核实）。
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
