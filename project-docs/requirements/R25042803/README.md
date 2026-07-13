---
需求编号: R25042803
任务名称: 数据集导出记录操作日志
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/28 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-028
---
# 数据集导出记录操作日志
## 任务描述
数据集导出成功后，后台管理系统（操作日志）没有相应的导出日志显示。
## 背景
原导出流程未接入操作日志，导出成功也无记录，审计/追溯困难。
## 目标
数据集导出成功后在操作日志中留痕。
## 设计方案
导出统一经"导出中心"（`ExportCenterServer`/`ExportCenterManage`）。`ExportCenterServer` 导出接口声明 `@Log(title="数据集", description="导出数据集/重试导出数据", businessType=BusinessType.EXPORT)`；导出任务异步执行，在 `ExportCenterManage` 任务成功分支（`exportTask.setExportStatus("SUCCESS")`）通过 `sysOperLogMapper.updateExportTimeAndCost(taskId, new Date(), costTime)` 回填完成时间与耗时，形成完整导出日志。
## 数据库设计
`sys_oper_log`：导出任务完成时写入/更新导出日志（含完成时间、耗时）。
## API设计
无新增或变更接口。复用导出中心导出/重试接口（其 `@Log` 自动记录）。
## 前端设计
- `dataset/index.vue`：`exportDatasetDataSmart` → `openMessageLoading`（导出中心），异步任务完成即产生日志。
## 后端设计
- `ExportCenterServer`：`@Log(...EXPORT)` 声明导出日志。
- `ExportCenterManage`：任务成功时 `sysOperLogMapper.updateExportTimeAndCost` 回填日志完成时间/耗时。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有导出中心 `@Log` + `updateExportTimeAndCost` 核对，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：ExportCenterServer/ExportCenterManage → CHG-028。
## 测试与验收
- 导出数据集成功 → 操作日志出现该导出记录（含完成时间、耗时）。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../exportCenter/server/ExportCenterServer.java`、`.../exportCenter/manage/ExportCenterManage.java`（`updateExportTimeAndCost`）
