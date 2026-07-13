---
需求编号: R25101510
任务名称: 有编辑权限即可取消发布并修正提示
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 有编辑权限即可取消发布并修正提示
## 任务描述
有编辑权限应就可以取消发布，且提示信息需更改（原提示不当）。
## 背景
仪表板取消发布（`cancelPublish`）原仅对管理权限开放或提示不准确。拥有编辑权限（authType=3）的用户也应能取消发布，且操作提示应与其权限语义一致。
## 目标
编辑权限用户可执行取消发布；相关提示信息准确。
## 设计方案
取消发布操作复用 `getAuth(curCanvasType, id, 3)`（编辑权限）校验，放行编辑权限用户的取消发布；同步调整提示文案。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='cancelPublish')`（约 679–701 行）：以 `getAuth(curCanvasType.value, data.id, 3)` 校验，无编辑权限才提示"没有管理和编辑权限"；通过则调用 `updatePublishStatus({id, status:0, type})` 取消发布。
## 后端设计
- 取消发布接口据前端传入执行 `status=0`；权限由 `SysAuthShareService` 顶层校验支撑（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree.operation` 的 `cancelPublish` 分支（`getAuth(...,3)`）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树 → CHG-SHARE-PANEL；后端权限 → CHG-009。
## 测试与验收
- 用仅编辑权限账号对"已发布"仪表板执行取消发布，操作成功且提示准确。
- 无编辑/管理权限账号执行取消发布，被正确拦截。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: cancelPublish）
