# R25100903 API 设计

> 数据源权限管理列表分页修复（任务分类：bug，已投产）

## 接口变更说明

本需求**未新增或变更**接口。分页由前端补齐与服务端查询参数（`pageNum`/`pageSize`）的联动，接口本身（`listPerm` / `listAllUser` / `listAllPost` / `listAllDept` / `listAllRole`）已支持分页，仅前端补齐 `total` 绑定与翻页回调。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：主权限列表 `permList` 的 `<pagination :total="permTotal" v-model:page="queryParams.pageNum" v-model:limit="queryParams.pageSize" @pagination="getList" />`（约 124–125 行）；用户/部门/岗位/角色标签页 `<pagination :total="userTotal/postTotal/deptTotal/roleTotal" ... @pagination="getAll*List" />`（约 335/377/419 行等）。

不涉及任何 API 调用变化，仅前端分页联动修复。

详见 [README.md](README.md)。
