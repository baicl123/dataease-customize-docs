# R25092511 API 设计

> 查看权限文件夹禁止复制/移动/新建/删除/重命名（任务分类：bug，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅前端在操作入口增加管理权限校验（`getDSAuth(id, 1)`），后端授权查询接口既有。

### 受影响链路（无接口变化）

- `datasource/index.vue`（CHG-FE-006）：`handleDatasourceTree`（约 1189 行）操作前 `getDSAuth(data.id, 1)`，无管理权限提示“没有管理权限”并拦截；`operation`（约 1200 行）对 `rename` 同样校验（约 1201–1207 行）。
- `DeResourceGroupOpt.vue`（CHG-FE-004）：写操作前权限判断。
- 后端 `SysAuthDrShareServiceImpl.selectAuth`（CHG-010）经 `/userInfo/dataSourceAuth` 返回授权类型，供前端判定。

详见 [README.md](README.md)。
