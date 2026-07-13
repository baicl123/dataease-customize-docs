---
需求编号: R25101514
任务名称: 子目录提升为独立文件夹后须保留顶层授权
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
# 子目录提升为独立文件夹后须保留顶层授权
## 任务描述
将"子目录"移动为"独立文件夹"（提升到根目录）时，原根目录对该子目录的授权没有保留。
## 背景
与 R25101512 相反：子目录被提升为顶层文件夹后，其顶层身份由"父目录"变为"自身"，原基于旧顶层的授权关系需重新归属/保留，否则移动后授权丢失、用户无法访问。
## 目标
子目录提升为独立文件夹后，原顶层对其的授权被保留（按新顶层重新建立归属）。
## 设计方案
在资源移动服务中，对 `dashboard`/`dataV` 类型：移动后重新计算 `getTopLevelResourceId`；若节点由非顶层变为顶层，则把原顶层对该节点的授权以"新顶层=自身"的口径迁移/保留，与数据集移动权限归属同构。
## 数据库设计
无（仅 `sys_auth_share` 类授权记录随移动重新归属）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='move')` 触发移动；移动后 `getTree()` 刷新。
## 后端设计
- `core/core-backend/.../modify/service/impl/SysAuthShareService.java`：
  - `getTopLevelResourceId`（约 342 行）对 `dataV`/`dashboard` 向上回溯；移动后重算顶层。
  - 移动逻辑在顶层身份变化时保留/迁移原授权（CHG-009）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与 `SysAuthShareService.getTopLevelResourceId` 的顶层重算及授权保留逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端授权归属 → CHG-009；前端移动 → CHG-SHARE-PANEL。
## 测试与验收
- 将某父目录下的子目录移动到根目录（成为独立文件夹）；移动后原用户对子目录的授权仍有效，可正常访问。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（getTopLevelResourceId / 移动授权归属）
