---
需求编号: R25102214
任务名称: 查看权限文件夹下的仪表板不应可编辑
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2025/10/22 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-SHARE-PANEL
---
# 查看权限文件夹下的仪表板不应可编辑
## 任务描述
仪表板位于"仅查看权限"的文件夹下时，仍然可以进行编辑（越权）。
## 背景
编辑权限应以"顶层文件夹"授权为准。若该仪表板所在顶层文件夹仅授予"查看"权限，却仍能进入编辑态，属于越权编辑。需让编辑入口/编辑请求严格按顶层授权（authType=3，编辑）判定。
## 目标
仅查看权限文件夹下的仪表板不可编辑；编辑入口隐藏/禁用，编辑请求被拦截。
## 设计方案
编辑入口（`resourceEdit` / 编辑器进入）与编辑保存请求统一以 `getAuth(curCanvasType, id, 3)` 或 `SysAuthShareService` 顶层 `isManager(...,3)` 判定；仅查看权限（不足编辑）时隐藏/禁用编辑入口并拦截保存。
## 数据库设计
无（依赖 `sys_auth_share` 授权位）。
## API设计
无新增或变更接口（修正编辑权限校验）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `resourceEdit`（约 798–821 行）：以 `getAuth(curCanvasType, resourceId, 3)` 校验，无编辑权限提示"没有编辑权限"并阻断。
- 编辑器进入（`views/dashboard/index.vue`、`pages/panel/main.ts`，CHG-FE-009）据授权决定只读/编辑态。
## 后端设计
- `SysAuthShareService.getTopLevelResourceId/isManager`（约 327–348 行）：以顶层资源判定编辑权限（authType=3）；保存接口据授权拒绝越权编辑（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与编辑权限顶层判定（`getAuth(...,3)` / `isManager(...,3)`）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端编辑授权 → CHG-009；前端编辑入口 → CHG-SHARE-PANEL / CHG-FE-009。
## 测试与验收
- 将某仪表板置于仅"查看"权限的文件夹下；该授权用户打开仪表板，编辑入口隐藏/禁用，尝试保存被拦截。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（resourceEdit）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getTopLevelResourceId / isManager）
