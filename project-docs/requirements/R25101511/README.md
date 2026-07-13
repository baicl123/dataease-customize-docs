---
需求编号: R25101511
任务名称: 移动仪表板/文件夹须记录操作日志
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
# 移动仪表板/文件夹须记录操作日志
## 任务描述
移动文件夹（及仪表板）操作没有记录到操作日志中，需补上。
## 背景
与数据集模块同类：资源的移动属于敏感操作，应写入操作日志（`@Log`）以便审计。原仪表板移动分支缺失日志，导致审计链不完整。
## 目标
仪表板/文件夹的"移动到"操作在后端记录操作日志（含资源名称、目标位置等）。
## 设计方案
在仪表板/数据大屏资源移动的后端服务（`DataVisualizationServer` / 资源树移动接口）上为移动操作补充 `@Log`（title="仪表板/数据大屏"，action=MOVE），记录移动前后位置。
## 数据库设计
无（仅操作日志表 `de_dv_log`/同类记录写入）。
## API设计
无新增或变更接口（仅增强既有移动接口的日志）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='move')`（约 457 后、菜单 command 'move' 约 120/227/254 行）触发移动；移动完成后刷新树。
## 后端设计
- 资源移动服务对 `dashboard`/`dataV` 类型追加 `@Log(MOVE)`，与数据集移动日志同构（CHG-009 权限/日志体系）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与"移动操作需补 `@Log`"的既有模式（数据集侧已落地）核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：仪表板树 → CHG-SHARE-PANEL；后端日志/权限 → CHG-009。
## 测试与验收
- 移动一个仪表板/文件夹后，在操作日志中可见对应 MOVE 记录（含资源名与目标位置）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（move 菜单/operation）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（权限/日志体系）
