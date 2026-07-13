---
需求编号: R25101106
任务名称: 点击重命名即提示无权限（数据源/数据集/资源树）
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 数据集
  - 资源树
任务分类: 可用性优化
优先级: 3
登记人: 罗春
登记日期: 2025-10-11
开发跟进人: 董婉晴
测试跟进人: 罗春
commit-id:
  - d55132e24
投产日期: 2026-01-22
updated: 2026-07-10
关联Change:
  - CHG-FE-004
  - CHG-FE-005
  - CHG-FE-006
---
# R25101106 - 点击重命名即提示无权限（数据源/数据集/资源树）
## 任务描述
点击重命名时就提示没有权限，而不是在重命名的保存时才提示，需要改为点击重命名按钮时就提示没有权限。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101106；登记人 罗春，登记日期 2025-10-11，投产日期 2026-01-22。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：此前重命名无权限只在保存提交后端时由 `isCreatorAndManager` 拦截并抛异常，用户体验差；本需求要求在前端入口即拦截。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：在资源树、数据集、数据源三处重命名入口做前置权限校验，无权限直接前端提示，不再进入重命名弹窗/保存流程。）
---
## 设计方案
总体设计：纯前端改造，在三个资源视图的 `operation(cmd, ...)` 方法对 `rename` 命令增加**前置异步权限校验**。校验复用系统既有的"创建者/管理员"权限接口，校验不通过则 `ElMessage.error` 并 `return`，阻止后续重命名弹窗与保存请求。后端与数据库零改动。
涉及模块：
- 资源树（`core/core-frontend/src/views/common/DeResourceTree.vue`）—— 覆盖数据源/数据集/仪表板等节点的统一操作入口。
- 数据集视图（`core/core-frontend/src/views/visualized/data/dataset/index.vue`）。
- 数据源视图（`core/core-frontend/src/views/visualized/data/datasource/index.vue`）。
为什么这样设计：权限的本质判定在服务端（`UserInfoController.isCreator` / `dataSourceAuth`），前端此前仅在保存时才触达该判定；将判定提前到点击重命名时调用同一接口，既保证判定权威（同源接口），又改善交互。该改动属于"前端授权门控"二次开发集合的一部分（对应 CHG-FE-004 资源树/工具栏、CHG-FE-005 数据集授权、CHG-FE-006 数据源授权），本需求的 rename 前置校验是其中的子集。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`DeResourceTree.vue`、`dataset/index.vue`、`datasource/index.vue`（均为前端视图层，未侵入后端核心类）
---
## 数据库设计
无数据库修改。本次改动仅在前端增加权限校验调用，未新增/调整任何表、字段或索引。
---
## API设计
复用系统既有接口，**未新增任何 API**：
- `GET userInfo/isCreator?resourceType={dataset|datasource|...}&resourceId={id}&authtype=3`
  - Controller：`io.dataease.modify.controller.UserInfoController#isCreator(String resourceType, long resourceId, Integer authtype)`（authtype 默认 3=编辑权限）
  - Service：`SysAuthShareService.isCreator(resourceType, resourceId)` → 按资源类型路由到 `coreDataSetExtMapper.queryAuth` / `sysAuthDrShareMapper` / `coreVisualiationExtMapper.queryDvAuth` 判定创建者。
  - 前端封装：`src/modify/api/getUserInfo.ts` 的 `isCreator(resourceType, resourceId)`。
- `GET userInfo/dataSourceAuth?resourceId={id}&authType=1`
  - Controller：`UserInfoController#getDataSourceAuth` → `SysAuthDrShareServiceImpl.selectAuth(userId, resourceId, authType)`。
  - 前端封装：`src/modify/api/getUserInfo.ts` 的 `getDSAuth(resourceId, authType)`。
详细接口见 [api.md](api.md)。
---
## 前端设计
页面变化：资源树、数据集列表、数据源列表三处的"重命名"右键/按钮操作，点击后立即弹权限提示（不再打开重命名输入框）。
权限控制：
- 资源树 / 数据集：`operation('rename', data, nodeType)` 改为 `async`，先 `await isCreator(curCanvasType, data.id)`；`flag.data` 为 false 时 `ElMessage.error('没有管理或编辑权限不能重命名！')` 并 `return`。
- 数据源：`operation('rename', data, nodeType)` 改为 `async`，先 `await getDSAuth(data.id, 1)`；`result.data` 为 false 时 `ElMessage.error('非管理员没有重命名的权限')` 并 `return`。
菜单调整：无。
按钮控制：仅对"重命名"命令增加门控；`delete`/`copy` 等命令逻辑未改动。
---
## 后端设计
本次需求**无后端代码改动**，全部复用既有权限校验链路：
- Controller：`UserInfoController`（既有，`isCreator` / `dataSourceAuth` 端点已存在）。
- Service：`SysAuthShareService.isCreator`、`SysAuthDrShareServiceImpl.selectAuth`（既有）。
- 权限校验：`isCreatorAndManager`（后端保存/移动时仍保留该拦截，作为兜底）。
- 事件：无新增。
---
## 实现记录
commit `d55132e24`（Author: dwq <2750792203@qq.com>，日期 2026-01-05，说明「点击重命名时就提示没有权限」）**已验证存在于代码仓**（`git cat-file -t` 确认对象类型 commit）。
改动文件（3 个，均在 `core/core-frontend`，+24 / -3）：
- `core/core-frontend/src/views/common/DeResourceTree.vue`：
  - `operation` 方法签名由 `(cmd, data, nodeType)` 改为 `async (cmd, data, nodeType)`；在 `rename` 分支调用 `await isCreator(curCanvasType.value, Number(data.id))`，`!flag.data` 时提示「没有管理或编辑权限不能重命名！」并 `return`（资源树统一入口，覆盖数据源/数据集/仪表板等节点）。
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`：
  - 同样将 `operation` 改为 `async`，`rename` 分支 `await isCreator("dataset", data.id)`，无权限提示并 `return`。
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`：
  - 同样将 `operation` 改为 `async`，`rename` 分支 `await getDSAuth(data.id, 1)`，无权限提示「非管理员没有重命名的权限」并 `return`。
关键代码（以 datasource 视图为例）：
```ts
const operation = async (cmd: string, data: Tree, nodeType: string) => {
  if (cmd === 'rename') {
    const result = await getDSAuth(data.id, 1);
    if (!result.data) {
      ElMessage.error('非管理员没有重命名的权限');
      return;
    }
  }
  if (cmd === 'copy') { handleCopy(data); return }
  // ... 其余命令
}
```
关联变更（已投产）：
- CHG-FE-004（frontend-views · 资源树/工具栏/工作台授权门控）：包含 `DeResourceTree.vue`。
- CHG-FE-005（frontend-visualization · 数据集授权分享集成）：包含 `dataset/index.vue`。
- CHG-FE-006（frontend-visualization · 数据源授权分类与权限门控）：包含 `datasource/index.vue`。
> 匹配判定：三个文件归属明确（inventory 直接给出 change_ids），属**硬匹配（commit 实证）**。注意这三个 CHG 是更大的二次开发权限门控变更集，本需求仅对应其中"重命名前置校验"子集。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；腾讯文档测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
