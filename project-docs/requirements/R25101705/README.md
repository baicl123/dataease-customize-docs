---
需求编号: R25101705
任务名称: 删除仪表板/数据大屏日志须记录 title
任务状态: 已投产
系统: BI
功能模块: 仪表板
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/17 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-SHARE-PANEL
  - CHG-009
---
# 删除仪表板/数据大屏日志须记录 title
## 任务描述
删除仪表板/数据大屏操作时，操作日志中没有记录 `title`（资源名称），需补上。
## 背景
删除是高危操作，操作日志应记录被删资源的名称（`title`/`name`）以便审计追溯。原删除分支 `@Log` 未携带 `title`，导致日志无法定位具体资源。
## 目标
删除仪表板/数据大屏时，操作日志准确记录被删资源的 `title`（名称）。
## 设计方案
在 `DeResourceTree.operation('delete')` 调用后端删除前，将资源名称传入删除接口的 `@Log(title=资源名称, action=DELETE)`；后端删除服务补充 `title` 字段写入日志（与数据集删除日志同构）。
## 数据库设计
无（仅操作日志表 `title` 字段写入）。
## API设计
无新增或变更接口（增强既有删除接口日志）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation(cmd==='delete')`（约 465–631 行）：确认删除前后携带 `data.name` 作为日志 `title`。
## 后端设计
- 资源删除服务对 `dashboard`/`dataV` 类型 `@Log` 补充 `title=资源名称`（CHG-009 日志体系）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与"删除日志须带 title"的既有模式核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：前端删除 → CHG-SHARE-PANEL；后端日志 → CHG-009。
## 测试与验收
- 删除一个仪表板/数据大屏；操作日志中出现对应 DELETE 记录且 `title` 为被删资源名称。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: delete）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（日志体系）
