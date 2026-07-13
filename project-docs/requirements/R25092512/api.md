# R25092512 API 设计

> 查看权限文件夹下数据源禁止编辑与授权管理（任务分类：bug，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅前端对编辑/授权入口增加管理权限校验，后端授权查询接口既有。

### 受影响链路（无接口变化）

- `datasource/index.vue`（CHG-FE-006）：编辑按钮 `datasourceEdit` 权限控制、rename 经 `getDSAuth(id, 1)` 拦截（约 1201 行）；授权按钮 `v-hasPerm="['datasourceAuth']"`（约 2046 行附近）且要求管理权限。
- `authDrShare.vue`（CHG-FE-001）：非管理权限不进入授权管理。
- 后端 `SysAuthDrShareServiceImpl.selectAuth`（CHG-010）经 `/userInfo/dataSourceAuth` 返回授权类型。

详见 [README.md](README.md)。
