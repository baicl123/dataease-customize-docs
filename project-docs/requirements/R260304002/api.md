# R260304002 API 设计

> 修复数据导出中心标签页数量显示（commit `5bf2cc240`）

## 接口变更说明

本需求不新增或变更后端接口，仅前端调用导出中心任务列表时的查询维度变化。

## 受影响接口（既有）

### 数据导出中心任务列表查询（exportTasks）

前端 `ExportExcel.vue` 在以下两处将由「按当前激活标签查询」改为「查询全部」：

- 切换标签 `handleClick(tab)`：`exportTasks(activeName.value)` → `exportTasks('ALL')`
- 定时刷新 `init` 中 `setInterval`：`exportTasks(activeName.value)` → `exportTasks('ALL')`

拿到全量任务后，前端再按 `ALL / IN_PROGRESS / SUCCESS / FAILED` 等标签分别统计数量并渲染到标签 `label`，从而修复「当前标签非全部时成功数量显示 0」的问题。

> 接口本身（`exportTasks` 入参与返回结构）未变，仅前端传入的 `activeName` 固定为 `'ALL'`。
