---
需求编号: R25101715
任务名称: 删除日志 oper_param 仅保留 id
任务状态: 已投产
系统: BI
功能模块: 仪表板,数据大屏
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/17 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-009
---
# 删除日志 oper_param 仅保留 id
## 任务描述
删除仪表板/数据大屏操作的日志中，`oper_param` 栏位内容过多，能否只保留 `id`。
## 背景
删除操作日志的 `oper_param` 原写入了较多冗余信息（如完整对象/名称等），既占存储也不利于审计聚焦。需求将其精简为仅记录资源 `id`。
## 目标
删除（仪表板/数据大屏）操作日志的 `oper_param` 仅记录资源 `id`。
## 设计方案
删除接口在写 `@Log` 的 `oper_param` 时，仅传入资源 `id`（移除原冗余字段），与数据集删除日志精简同构。
## 数据库设计
无（仅日志表 `oper_param` 内容变化）。
## API设计
无新增或变更接口。
## 后端设计
- 资源删除服务（`VisualizationStoreServer`/删除接口，`@Log`）将 `oper_param` 设置为资源 `id`（CHG-009 日志体系）。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue` 的 `operation('delete')` 仅向上传递 `id` 作为日志参数。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与删除日志 `oper_param` 精简逻辑核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：后端日志 → CHG-009。
## 测试与验收
- 删除一个仪表板/数据大屏；操作日志 `oper_param` 仅含该资源 `id`。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../modify/service/impl/SysAuthShareService.java`（日志体系）
