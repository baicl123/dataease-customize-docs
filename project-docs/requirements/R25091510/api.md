# R25091510 API 设计

> 移除数据源管理员特殊权限（任务分类：功能拓展与增强，已投产）

## 接口变更说明

本需求**未新增或变更**任何接口。仅在数据源授权对话框与管理员保护逻辑中调整“管理员”特殊权限的处理：移除管理员在授权时的特殊放行，并对“最后一个管理员”做删除/编辑保护。

### 受影响链路（无接口变化）

- 授权对话框 `authDrShare.vue`（CHG-FE-001）：`adminCount` 计算（约 2972–2973 行）统计当前管理员数量；当 `authDetails === 1 && adminCount === 1` 时禁用相关操作（约 73、117 行），防止移除最后一个管理员；管理员模板（约 163 行）。
- 后端 `SysAuthDrShareServiceImpl`（CHG-010）：`checkAdminCount*` 系列方法在删除/更新权限前校验管理员数量，确保至少保留一个管理员。
- 授权接口 `authDrShare.js`（CHG-FE-002）及控制器 `SysAuthDrShareController`（`/system/authDrShare/*`：`updateEditPerm` 约 342、`updatePermTables` 约 137、`delete` 约 49、`addPermAuth` 约 109 行）未变更签名，仅内部增加管理员数量校验。

详见 [README.md](README.md)。
