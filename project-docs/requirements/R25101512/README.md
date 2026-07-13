---
需求编号: R25101512
任务名称: 编辑根目录移入管理根目录后源权限须清理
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
  - CHG-009
  - CHG-SHARE-PANEL
---
# 编辑根目录移入管理根目录后源权限须清理
## 任务描述
将"编辑权限的根目录"移动到"管理权限的根目录"下后，源根目录的权限没有被删除（仍残留）。
## 背景
仪表板/数据大屏以文件夹（顶层 `pid='0'` 的根目录）为授权单元。当一个根目录被移动到另一个根目录下时，其"顶层身份"发生变化，原以旧顶层 id 记录的授权应随之清理/迁移，否则会出现权限残留、与原策略不一致。
## 目标
根目录移动后，源根目录的原授权被正确清理（或按新顶层重新归属），不再残留。
## 设计方案
在资源移动服务中，对 `dashboard`/`dataV` 类型移动：先据 `getTopLevelResourceId` 判定顶层变化，若源为顶层根目录且移动后不再是顶层，则对源顶层执行授权清理（`deleteAllAuth`），再按新顶层建立归属，与数据集移动权限清理同构。
## 数据库设计
无（仅 `sys_auth_share` 类授权记录随移动清理/归属）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='move')` 触发移动；移动后 `getTree()` 刷新。
## 后端设计
- `core/core-backend/.../modify/service/impl/SysAuthShareService.java`：
  - `deleteAllAuth / deleteAllSubsetPermissionsWithVisited`（约 838/877 行）对 `dashboard`/`dataV` 递归清理授权（非 dataset 分支走子集权限清理，约 879 行）。
  - 移动时结合 `getTopLevelResourceId` 判定顶层变化，清理源根目录授权（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `SysAuthShareService.deleteAllAuth` 的 `dashboard`/`dataV` 处理及顶层判定核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端授权清理 → CHG-009；前端移动 → CHG-SHARE-PANEL。
## 测试与验收
- 对一个仅"编辑权限"的根目录 A 执行移动到"管理权限"根目录 B 下；移动后 A 的原授权记录被清理，A 继承 B 的顶层策略。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（deleteAllAuth / getTopLevelResourceId）
