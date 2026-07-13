# R25251604 API 设计

> Excel数据源替换/追加数据仅管理权限可操作（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**未新增接口**，而是**复用**鉴权接口 `GET userInfo/dataSourceAuth` 作为 Excel“替换/追加数据”的前置权限闸门。

### 复用接口

- `GET userInfo/dataSourceAuth?resourceId={id}&authType=1`
  - 后端：`UserInfoController.dataSourceAuth`（约 76 行）→ `SysAuthDrShareServiceImpl.selectAuth(userId, resourceId, authType)`，`authType=1` 表示管理权限。
  - 前端：`getDSAuth(resourceId, authType)`（`@/modify/api/getUserInfo.ts`）封装该请求。

### 受影响链路（前端闸门）

- `datasource/index.vue` 的 `uploadExcel(editType)`（约 1538 行）：
  ```ts
  const result = await getDSAuth(nodeInfo.id.toString(), 1)
  if (!result.data) {
    ElMessage.error('没有管理权限')
    return
  }
  ```
  `editType` 0=替换数据、1=追加数据；无管理权限则拦截，仅管理权限用户可执行 Excel 替换/追加。

### 关键文件

- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006，`uploadExcel` 1538 行）
- `core/core-frontend/src/modify/api/getUserInfo.ts`（`getDSAuth`）
- `core/core-backend/src/main/java/io/dataease/modify/controller/UserInfoController.java`（CHG-010 相关，`dataSourceAuth` 76 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010，`selectAuth`）
- `core/core-frontend/src/permission.ts`（CHG-FE-008）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
