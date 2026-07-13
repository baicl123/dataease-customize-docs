# R25102407 API 设计

> 切换授权维度时部门树不刷新（commit `32111d4e` — **仓库中不存在，待核实**）

## 接口变更说明

> ⚠️ 数据质量待核实：CSV 登记的 commit 在仓库中不存在，无法核对真实改动。以下为基于当前代码的推断。

本需求为**纯前端交互优化**，**未新增或变更**任何 HTTP 接口。

### 受影响内部链路（无接口变化，待核实）

- `core/core-frontend/src/components/modify/authDrShare.vue`：授权维度（tab）切换处理函数调整，左侧固定部门树（`deptOptions` / `deptTreeRef`）不再随维度切换重新加载，保留展开/选中状态（参考数据集模块已有做法）。

