# R25092509 API 设计

> 权限列表编号前增加授权维度类型列（任务分类：可用性优化，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。纯前端列表列展示调整，无后端/接口改动。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：权限列表（约 53 行）在 selection 列（约 54 行）之后、原 ID 列（约 66 行）之前新增“类型”列（约 55–65 行，`prop="authObjType"`），通过 `getTypeDisplayName`（约 2848 行）将 `authObjType`（user/dept/post）映射为用户/部门/岗位展示。
- 不涉及任何 API 调用变化，仅前端表格列展示。

详见 [README.md](README.md)。
