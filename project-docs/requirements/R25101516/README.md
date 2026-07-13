---
需求编号: R25101516
任务名称: 重命名操作须记录到日志
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: 日志优化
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
# 重命名操作须记录到日志
## 任务描述
重命名仪表板/文件夹没有记录到操作日志中，需补上。
## 背景
重命名属于敏感维护操作，应写入操作日志便于审计。原仪表板重命名分支缺失 `@Log`，审计链不完整（与 R25101511 移动日志同类）。
## 目标
仪表板/文件夹的"重命名"操作在后端记录操作日志（含原名称/新名称）。
## 设计方案
在仪表板/数据大屏资源重命名的后端服务上补充 `@Log`（title="仪表板/数据大屏"，action=RENAME），记录重命名前后名称。
## 数据库设计
无（仅操作日志表写入）。
## API设计
无新增或变更接口（增强既有重命名接口日志）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='rename')`（约 458 行起）触发重命名弹窗（`DeResourceGroupOpt`），完成后 `getTree()` 刷新。
## 后端设计
- 资源重命名服务对 `dashboard`/`dataV` 类型追加 `@Log(RENAME)`，与数据集重命名日志同构（CHG-009 日志体系）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与"重命名需补 `@Log`"的既有模式核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树 → CHG-SHARE-PANEL；后端日志 → CHG-009。
## 测试与验收
- 重命名一个仪表板/文件夹后，在操作日志中可见对应 RENAME 记录（含原/新名称）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: rename）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（日志体系）
