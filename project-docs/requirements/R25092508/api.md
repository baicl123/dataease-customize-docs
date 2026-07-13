# R25092508 API 设计

> 删除和更新权限时校验管理员数量（任务分类：功能拓展与增强，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在既有授权删除/更新接口内部增加管理员数量校验，无签名变化。

### 受影响链路（无接口变化）

- 删除授权：`SysAuthDrShareController.delete`（CHG-010 相关） → `SysAuthDrShareServiceImpl.checkAdminCountBeforeDelete`（约 232 行）查询 `countAdminsByResourceId`，若删除后管理员数 ≤ 0 抛 `RuntimeException("不能删除所有管理员，至少需要保留一个管理员")`（约 282 行）。
- 更新授权：`checkAdminCountBeforeUpdate`（约 776 行附近）对应校验，保证至少保留一个管理员。
- 前端 `authDrShare.vue`（CHG-FE-001）：管理员行（`authDetails === 1`）在 `adminCount === 1` 时禁用下拉与删除按钮（约 73、117 行），界面拦截。

详见 [README.md](README.md)。
