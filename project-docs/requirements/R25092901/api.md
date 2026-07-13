# R25092901 API 设计

> 优化查看权限文件夹内新建提示信息（任务分类：bug，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端提示文案调整，无后端/接口改动。

### 受影响链路（无接口变化）

- 数据源视图 `datasource/index.vue`（CHG-FE-006）：新建按钮 `v-hasPerm="['datasourceCreate']"`（约 2076 行，无新建权限时按钮直接隐藏）；树节点右键菜单“新建文件夹”选项按 `hasFolderCreatePerm`（约 207、213、236 行）条件返回，无权限时不展示。
- 资源操作弹窗 `DeResourceGroupOpt.vue`（CHG-FE-004）：新建/保存时的权限校验与提示。

仅前端提示文案/入口可见性调整，不涉及任何 API 调用变化。

详见 [README.md](README.md)。
