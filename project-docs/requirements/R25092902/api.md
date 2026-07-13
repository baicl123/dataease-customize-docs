# R25092902 API 设计

> 无权限新建前置拦截（任务分类：用户交互逻辑变更，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅调整前端新建入口的权限可见性（`v-hasPerm` 与菜单项权限过滤），后端新建/保存接口保持不变，权限仍由后端接口兜底校验。

### 受影响链路（无接口变化）

- 数据源视图 `datasource/index.vue`（CHG-FE-006）：新建按钮 `v-hasPerm="['datasourceCreate']"`（约 2076 行）；树右键菜单基于 `hasCreatePerm`/`hasFolderCreatePerm`（约 206–207 行）过滤“新建数据源/新建文件夹”项（约 213/227/236 行）。
- 资源操作弹窗 `DeResourceGroupOpt.vue`（CHG-FE-004）：新建/保存入口与提示。

不涉及任何 API 调用变化，仅前端入口权限前置控制。

详见 [README.md](README.md)。
