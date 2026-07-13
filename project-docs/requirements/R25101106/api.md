# R25101106 - API 明细

> 本需求为纯前端改造，**未新增任何 API**，复用系统既有权限校验接口。

## GET /userInfo/isCreator

- 用途：判断当前用户是否为指定资源的创建者/管理员（用于重命名前置权限校验）。
- 参数（query）：
  - `resourceType`（string）：资源类型，如 `dataset` / `datasource` / 仪表板类型等。
  - `resourceId`（long）：资源 ID。
  - `authtype`（int，可选，默认 3）：权限类型，3 = 编辑权限。
- 返回：`boolean`（true = 有权限）。
- 实现链路：
  - Controller：`io.dataease.modify.controller.UserInfoController#isCreator(String resourceType, long resourceId, Integer authtype)`
  - Service：`SysAuthShareService.isCreator(resourceType, resourceId)` → 按类型路由 `coreDataSetExtMapper.queryAuth` / `sysAuthDrShareMapper` / `coreVisualiationExtMapper.queryDvAuth`
  - 前端封装：`src/modify/api/getUserInfo.ts` 的 `isCreator(resourceType, resourceId)`

## GET /userInfo/dataSourceAuth

- 用途：判断当前用户对数据源的指定类型权限（用于数据源重命名前置校验）。
- 参数（query）：
  - `resourceId`（long）：数据源 ID。
  - `authType`（int）：权限类型，本需求传 `1`。
- 返回：`boolean`。
- 实现链路：
  - Controller：`UserInfoController#getDataSourceAuth` → `SysAuthDrShareServiceImpl.selectAuth(userId, resourceId, authType)`
  - 前端封装：`src/modify/api/getUserInfo.ts` 的 `getDSAuth(resourceId, authType)`
