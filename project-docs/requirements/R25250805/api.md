# R25250805 API 设计

> 数据源管理增加授权功能（含文件夹联结）（无 commit，源码检索 + inventory.tsv 推断，数据质量待核实）

## 接口变更说明

本需求**新增**了数据源/文件夹授权管理控制器 `SysAuthDrShare`（统一前缀 `/system/authDrShare`），覆盖授权的增删改查、文件夹级联、表清单与列权限。

### 新增接口（CHG-010 后端 / CHG-FE-002 前端 API）

- `GET /system/authDrShare/list` — 授权分页列表（`listPerm`）
- `GET /system/authDrShare/listAll` — 全部授权列表（`listAllPerm`）
- `POST /system/authDrShare/delete` — 删除授权（`deleteDrAuth`，含文件夹级联清理）
- `GET /system/authDrShare/deptTree` — 部门树（`deptTreeSelect`）
- `GET /system/authDrShare/allUserList` / `allDeptList` / `allPostList` / `allRoleList` — 可选授权对象列表
- `POST /system/authDrShare/addPermAuth` — 新增授权（`addPermAuth`，含 include/exclude 表与权限位合并）
- `POST /system/authDrShare/updatePermTables` — 更新表清单（见 R25251602）
- `POST /system/authDrShare/updateAllPerm` / `updateBatchAllPerm` — 批量更新授权
- `POST /system/authDrShare/updateEditPerm` — 更新编辑/管理权限（见 R25250804）
- `POST /system/authDrShare/saveColumnPermissions` — 保存列权限

### 受影响链路（文件夹联结/级联）

- 删除文件夹授权：`SysAuthDrShareServiceImpl.deleteAllDrAuth` → `collectAuthKeysByDatasourceTree`（约 1307 行，沿数据源树收集所有下级 `dataResourceId` 的授权键）→ `deleteAllDrAuthWithVisited`；`deleteChildrenDrAuth` → `deleteChildrenDrAuthInternal`，实现权限沿文件夹树向下级数据源级联清理。

### 关键文件

- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthDrShareController.java`（CHG-010）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010）
- `core/core-backend/src/main/java/io/dataease/modify/domain/SysAuthDrShare*.java`（CHG-010）
- `core/core-backend/src/main/resources/mybatis/SysAuthDrShareMapper.xml`（CHG-010）
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001）
- `core/core-frontend/src/api/authDrShare.js`（CHG-FE-002）

> ⚠️ 无 commit 可核对，以上为源码检索 + inventory.tsv 文件→CHG 匹配推断，需人工复核。
