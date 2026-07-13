---
需求编号: R260320013
任务名称: 数据源批量配置权限支持按资源批量提交
任务状态: 已投产
系统: BI
功能模块:
  - 若依
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026-03-23
开发跟进人: 陈泽林
测试跟进人: 
commit-id:
  - 7ee1a7b2
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-010
  - CHG-FE-001
  - CHG-FE-002
---
# R260320013 - 数据源批量配置权限支持按资源批量提交
## 任务描述
来自腾讯文档的任务描述（原文）：
> 数据源批量配置权限没有 schema
补充理解：在数据源权限管理页面对多个授权对象（用户/部门/岗位/角色）批量配置表权限、基础权限与列权限时，原实现是前端对勾选的每一个授权对象**逐条循环调用**单条更新接口（`updateAllPerm`），授权对象较多时会产生大量并发请求、网络开销大且部分失败不易感知。本需求通过新增一个批量接口，将同一数据资源下的多个授权对象一次性提交，减少请求数并保持与单条更新一致的权限校验与镜像同步行为。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：feat：新功能
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断的业务背景，供参考。
数据源权限（`sys_auth_dr_share` 体系）支持对用户、部门、岗位、角色四类授权对象配置表级（include/exclude 表）、编辑权限、列权限。运营在给一批用户配置相同权限时，前端原先采用 for 循环逐个调用 `updateAllPerm`，存在以下问题：
1. 请求数与授权对象数成正比，授权对象多时浏览器并发受限、耗时长；
2. 单条失败被 `try/catch` 吞掉后仅前端计数，失败明细不回传；
3. 列权限仍走原有单条 `saveColumnPermissions`，与表权限分散在两个链路，口径不统一。
---
## 目标
- 新增后端批量接口，按 `dataResourceId` 聚合多个授权对象，顺序执行 insert / update，返回 `total/success/failed/errors` 汇总；
- 前端改为单次请求提交全部勾选对象，并据返回结果区分“全部成功 / 部分失败 / 全部失败”给出提示；
- 自定义列权限仍沿用单条保存接口（避免扩大后端改动范围），但失败也纳入汇总计数。
---
## 设计方案
- 后端 `SysAuthDrShareController` 新增 `POST /system/authDrShare/updateBatchAllPerm`，入参为 `SysAuthDrShareRequest`（含 `dataResourceId` + `sysAuthDrShares` 列表）。接口内对每个授权对象：
  - 空对象、空授权对象 ID 直接计入 `errors`；
  - 顶级管理员（`isTopLevel`）调用 `checkAdminCountBeforeUpdate` 做管理员数量校验；
  - 按 `authObjType` 映射 `authObjId`（user→userId / dept→deptId / post→postId / role→roleId）；
  - 查 `selectCount` 判断已存在则 `updateAllPerm`，否则 `insertPermAuth`；
  - 异常捕获进 `errors`，最终返回成功数与失败明细。
- 前端 `authDrShare.vue` 的 `confirmBatchConfig` 由“循环 await 单条”重构为：组装 `sysAuthDrShares` 数组 → 单次 `updateBatchAllPerm` → 据 `result.success/errors` 提示；自定义列权限仍逐条 `saveColumnPermissions` 并合并失败。
- 接口设计：见 [api.md](api.md)
- 涉及原版文件：`core/core-backend/.../modify/controller/SysAuthDrShareController.java`、`core/core-frontend/src/api/authDrShare.js`、`core/core-frontend/src/components/modify/authDrShare.vue`（均为既有文件，侵入核心权限类）
---
## 数据库设计
无数据库结构变更。复用既有 `sys_auth_dr_share` / `sys_auth_dr_share_table` / `sys_auth_dr_share_column` 等权限表，批量接口仅在逻辑层按 `dataResourceId` 聚合写入，未新增表或字段。
---
## API设计
新增接口 `POST /system/authDrShare/updateBatchAllPerm`：
- 请求体：`{ dataResourceId: string, sysAuthDrShares: SysAuthDrShare[] }`
- 响应：`{ total, success, failed, errors: string[], msg }`
- 详细字段、请求/响应示例见 [api.md](api.md)
---
## 前端设计
- `core/core-frontend/src/components/modify/authDrShare.vue`
  - `confirmBatchConfig` 重写：保存 `userCount = ids.value.length` 后，组装 `sysAuthDrShares`（每个对象含 `id/authDetails/includeTables/excludeTables/authObjType/dataResourceId/isTopLevel` + 按类型补 `postId/deptId/userId/roleId`），单次 `await updateBatchAllPerm({ dataResourceId, sysAuthDrShares })`；
  - 据 `result.success`、`failedCount` 与 `errors` 区分 `ElMessage.success/warning/error`；`console.error` 输出失败明细；
  - 自定义列权限（`finalColumnPermissions` 非空）仍逐条 `saveColumnPermissions`，失败则 `successCount-1` 并合并进 `errors`；
  - 用 `try/finally` 保证 `loading.close()`。
- `core/core-frontend/src/api/authDrShare.js`
  - 新增 `updateBatchAllPerm(query)`：`POST /system/authDrShare/updateBatchAllPerm`。
---
## 后端设计
- 新增 `SysAuthDrShareController.updateBatchAllPerm`
  - 参数校验：空 `dataResourceId` / 空 `sysAuthDrShares` 直接返回错误；
  - 循环处理：空对象、空 `authObjId` 进 `errors`；顶级管理员走 `checkAdminCountBeforeUpdate`；
  - `existingRecords==0` → `insertPermAuth`，否则 `updateAllPerm`；`affectedRows>0` 则 `success++`；
  - 返回 `AjaxResult`（含 total/success/failed/errors）。
- 复用既有 `SysAuthDrShareService` 的 `insertPermAuth` / `updateAllPerm` / `selectCount` / `checkAdminCountBeforeUpdate`，未新增 Service 方法。
---
## 实现记录
commit `7ee1a7b2`（优化批量授权，作者 czl）：
- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（+85 行）
  - 新增 `updateBatchAllPerm` 方法，实现上述批量聚合逻辑与错误收集。
- `core/core-frontend/src/api/authDrShare.js`（+7 行）
  - 新增 `export function updateBatchAllPerm(query)`。
- `core/core-frontend/src/components/modify/authDrShare.vue`（~103 行改动）
  - `confirmBatchConfig` 由循环单条改为单次批量请求；导入由 `updateAllPerm` 换为 `updateBatchAllPerm`；新增 `finalColumnPermissions` 单条保存分支与 `errors` 汇总提示。
关键代码（后端批量核心片段）：
```java
for (SysAuthDrShare sysAuthDrShare : sysAuthDrShareRequest.getSysAuthDrShares()) {
    // ... 管理员校验、authObjId 映射（user/dept/post/role）...
    int existingRecords = sysAuthDrShareService.selectCount(...);
    if (existingRecords == 0) { affectedRows = sysAuthDrShareService.insertPermAuth(request); }
    else { affectedRows = sysAuthDrShareService.updateAllPerm(sysAuthDrShare); }
    if (affectedRows > 0) success++; else errors.add("...未更新到任何授权记录");
}
```
---
## 测试与验收
- 单元测试：结果未记录（CSV 未登记）
- SIT（L2）：同步 L2 日期 20260326，状态未单独记录
- UAT（L6）：状态未记录
- 验收要点（建议）：多授权对象批量保存后逐个核对权限生效；部分对象失败时提示与 `errors` 明细正确；列权限与表权限最终一致。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-010（SysAuthDrShare 后端）、CHG-FE-001（authDrShare.vue）、CHG-FE-002（authDrShare.js）
---
