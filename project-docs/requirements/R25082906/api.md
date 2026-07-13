# R25082906 API 设计

> 创建数据源防止保存按钮重复点击（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增或变更**任何接口。仅前端增加加载态守卫，防止保存按钮重复点击（双提交）。

### 受影响链路（无接口变化）

- `form/index.vue`（`dsLoading` 状态，CHG-FE-006）：
  - `saveDS` 进入时 `dsLoading.value = true`（约 453 行），finally 中 `dsLoading.value = false`（约 462/472/476/504 行）。
  - 保存按钮点击处理 `if (dsLoading.value === true) { ... dsLoading.value = true ... }`（约 639/656 行），保存进行中拦截重复触发。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`（CHG-FE-006）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
