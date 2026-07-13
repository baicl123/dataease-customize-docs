# R25092503 API 设计

> 优化权限管理弹窗 include/exclude 显示稳定性（任务分类：页面优化，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端显示稳定性优化，无后端/接口改动。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：权限列表 `el-table` 的 `v-loading="loading"`（约 53 行）与 include（约 80 行）/exclude（约 93 行）列渲染逻辑；优化表清单加载完成后 include/exclude 列的显示时机，消除打开弹窗后延迟 2–3 秒才出现的观感。
- 不涉及任何 API 调用变化，仅前端表格加载/列渲染时序调整。

详见 [README.md](README.md)。
