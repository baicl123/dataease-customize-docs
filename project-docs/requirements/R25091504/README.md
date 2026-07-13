---
需求编号: R25091504
任务名称: 数据集导出日志完成时间准确
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: 日志优化
优先级: 5
登记人: 罗春
登记日期: 2025/11/15 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2026年1月8日
updated: 2026-07-13
关联Change:
  - CHG-028
---
# 数据集导出日志完成时间准确
## 任务描述
数据集"导出"按钮点击时即记录一条"成功"的操作日志，但其操作完成时间与实际导出完成时间不符（点了就记成功，实际还在排队/执行）。
## 背景
原导出在点击入口即记"成功"日志，完成时间取点击时刻，与异步导出真实完成时刻不一致，日志失真。
## 目标
导出日志的"完成时间"应为导出任务实际完成时刻，状态与真实执行结果一致。
## 设计方案
导出改为异步任务：点击仅入队（`ExportCenterServer` `@Log` 记录任务创建），真正完成时由 `ExportCenterManage` 在成功分支 `exportTask.setExportStatus("SUCCESS")` 后调用 `sysOperLogMapper.updateExportTimeAndCost(taskId, new Date(), costTime)`，用任务实际完成时刻 `new Date()` 与真实耗时回填日志。失败分支则标记 `FAILED`。日志完成时间不再等于点击时间。
## 数据库设计
`sys_oper_log`：导出完成/失败时更新 `export_time`/`cost_time` 与状态。
## API设计
无新增或变更接口。
## 前端设计
- `dataset/index.vue`：`exportDatasetDataSmart` → 导出中心异步任务，结果以任务状态呈现。
## 后端设计
- `ExportCenterManage`：任务成功 `updateExportTimeAndCost(taskId, new Date(), costTime)`；失败标记 `FAILED` 并 `updateById`。
## 实现记录
- 无 commit 可 `git show`。据 CSV 描述与现有 `updateExportTimeAndCost(new Date(), costTime)` 核对，完成时间取真实完成时刻，与需求一致 → 标注"数据质量待核实"。
- CHG 关联：ExportCenterManage → CHG-028。
## 测试与验收
- 点击导出 → 日志完成时间 = 导出实际完成时刻（非点击时刻）；失败任务状态为 FAILED。
## Review记录
（无）
## 参考资料
- 源码：`core/core-backend/.../exportCenter/manage/ExportCenterManage.java`（`updateExportTimeAndCost`、状态更新）
