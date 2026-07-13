# R25250804 API 设计

> 数据源管理放开编辑按钮权限（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**新增/变更**了授权类接口（与数据源授权功能共用 `SysAuthDrShare` 控制器），用于把“编辑/管理”权限授予指定用户/部门/岗位。

### 新增/变更接口

- `POST /system/authDrShare/updateEditPerm`
  - 请求体：`SysAuthDrShare`（含 `dataResourceId`、`authObjType`/`authObjId`、`authDetails` 等）
  - 行为：`SysAuthDrShareServiceImpl.updateEditPerm` 先 `checkAdminCountBeforeUpdate` 防管理员归零，再 `upsertPermAuthByMode(..., "edit_perm")` 写入/更新编辑权限（资源级授权，不同步 Oracle 存储）。
  - 前端调用：`authDrShare.js` 的 `updateEditPerm`；授权弹窗 `authDrShare.vue` 设置编辑/管理权限后提交。

### 受影响链路（前端消费）

- `datasource/index.vue` 编辑按钮（约 2032 行）：可见性条件为 `data.leaf && type !== 'Excel' && type !== 'superFolder' && (permissions 为空(管理员) || permissions.includes('datasourceEdit'))`。被授权 `datasourceEdit` 的用户现可看到并点击编辑按钮（原仅创建人可编辑）。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010，`updateEditPerm` 804 行）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001）
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006）
- `core/core-frontend/src/permission.ts`（CHG-FE-008，`datasourceEdit` 常量）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
