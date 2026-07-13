---
需求编号: R25101505
任务名称: 在仅查看/导出权限的文件夹中新建提示信息不正确
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2025/10/15 0:00
开发跟进人: 刘兴娟
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 在仅查看/导出权限的文件夹中新建提示信息不正确
## 任务描述
在有查看、导出权限（但无管理/编辑权限）的文件夹中新建仪表板时，出现的提示信息有问题（与实际权限语义不符）。
## 背景
在文件夹下新建仪表板/子文件夹，前端 `DeResourceTree.vue` 的 `addOperation` 会先 `isCreator(curCanvasType.value, id)` 校验。当当前用户对所在文件夹仅有查看/导出权限时，校验失败并弹出"没有管理或编辑权限"之类提示，但语义上"在已授权文件夹内新建子资源"本应被允许或给出准确提示，原提示不准确。
## 目标
修正仅拥有查看/导出权限的文件夹内"新建"操作的提示信息，使其与真实权限语义一致（允许则说明可新建，不允许则提示准确原因）。
## 设计方案
在 `addOperation('newLeaf'/'newFromTemplate')` 中细化权限分支：对所在文件夹按真实授权类型判断"是否可新建子资源"，并在不满足时给出准确的提示文案，而非笼统的"没有管理或编辑权限"。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `addOperation`（约 707–763 行）：`newLeaf` 分支在 `isCreator` 校验失败时，区分"所在文件夹仅查看/导出权限"等情况，给出准确提示；同时 `newLeaf` 还需 `vertifyAuth('boardNewEmpty')`、`newFromTemplate` 需 `vertifyAuth('boardNewTemplate')` 的功能权限校验（约 722–729 行）。
## 后端设计
- `SysAuthShareService` 的顶层权限判定（`getTopLevelResourceId` / `isManager`）为前端校验提供数据支撑（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `DeResourceTree.addOperation` 的 `isCreator` 校验及提示分支核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树/新建 → CHG-SHARE-PANEL；后端权限 → CHG-009。
## 测试与验收
- 用仅查看/导出权限账号进入已授权文件夹，点击新建，确认提示信息准确（或在允许时可直接新建）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（addOperation）
