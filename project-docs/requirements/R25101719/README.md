---
需求编号: R25101719
任务名称: 仪表板删除日志 title 为空
任务状态: 已投产
系统: BI
功能模块: 仪表板,数据大屏
任务分类: 日志优化
优先级: 5
登记人: 董婉晴
登记日期: 2025/10/17 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-009
  - CHG-SHARE-PANEL
---
# 仪表板删除日志 title 为空
## 任务描述
仪表板删除操作的日志中 `title` 为空（应记录被删仪表板名称）。
## 背景
与 R25101705 同源：删除操作日志的 `title` 字段未正确传入资源名称，导致审计时无法从日志直接定位被删资源。需补上 `title`。
## 目标
删除仪表板/数据大屏时，操作日志 `title` 准确记录被删资源名称（非空）。
## 设计方案
删除接口在 `@Log(title=资源名称)` 中传入 `data.name`；前端 `DeResourceTree.operation('delete')` 在确认删除时把名称传给后端日志。
## 数据库设计
无（仅日志表 `title` 填充）。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation('delete')`（约 465–631 行）：确认删除时携带 `data.name` 作为日志 `title`。
## 后端设计
- 资源删除服务（`VisualizationStoreServer`）删除 `@Log` 补充 `title=资源名称`（CHG-009 日志体系）。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与删除日志 `title` 填充逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：前端删除 → CHG-SHARE-PANEL；后端日志 → CHG-009。
## 测试与验收
- 删除一个仪表板/数据大屏；操作日志 `title` 为被删资源名称（非空）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`（operation: delete）
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（日志体系）
