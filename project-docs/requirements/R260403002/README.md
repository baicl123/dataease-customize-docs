---
需求编号: R260403002
任务名称: 新增行列权限批量删除
任务状态: 已投产
系统: BI
功能模块: DataEase,若依
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/4/3 17:34
开发跟进人: 陈泽林
commit-id:
  - 8d7dcbc8
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
  - CHG-013
  - CHG-015
---
# 新增行列权限批量删除
## 任务描述
新增"行列权限"的批量删除能力（在"已设置行列权限对象"列表中批量移除选中对象的行/列权限）。
## 背景
行列权限（行权限 CHG-013 / 列权限 CHG-015）原仅支持单对象删除。运维中常需一次性清理多个对象的行列权限，需提供批量删除入口。
## 目标
在行列权限管理界面提供批量删除按钮，一次移除多个对象在当前数据集上的全部行权限与列权限（不影响资源基础授权）。
## 设计方案
- 后端新增 `DatasetRowPermissionsController.batchDeletePermissionTargets`（POST），调用 `DatasetRowPermissionsService.batchDeletePermissionTargets`（事务内循环复用单对象删除逻辑）。
- 前端 `shareComponent.vue` 增加批量删除 UI；`authShare.js` 增加对应请求；多语言补充按钮文案。
## 数据库设计
无 DDL（复用行/列权限既有表，删除其记录）。
## API设计
新增接口，详见 [api.md](api.md)。
## 前端设计
- `core/core-frontend/src/components/modify/shareComponent.vue`（commit `8d7dcbc8`，+63）：批量删除 UI 与交互（CHG-FE-001）。
- `core/core-frontend/src/api/authShare.js`（+16）：批量删除请求封装。
- `core/core-frontend/src/locales/{zh-CN,en,tw,en-US}.ts`：按钮文案。
## 后端设计
- `core/core-backend/.../modify/controller/DatasetRowPermissionsController.java`（+18）：`@PostMapping("/batchDeletePermissionTargets")` 批量删除端点。
- `core/core-backend/.../modify/service/impl/DatasetRowPermissionsService.java`（+44）：`batchDeletePermissionTargets`（`@Transactional`，校验请求非空、遍历 `deletePermissionTarget` 删除行/列权限），返回受影响行数（CHG-013/CHG-015）。
## 实现记录
- commit `8d7dcbc8`（新增批量删除功能）：`DatasetRowPermissionsController.java`(+18)、`DatasetRowPermissionsService.java`(+44)、`authShare.js`(+16)、`shareComponent.vue`(+63)、4 个 locales(+21)。
## 测试与验收
- 在数据集行列权限"已设置对象"列表勾选多个对象 → 批量删除 → 这些对象的行/列权限被清除，资源基础授权不受影响。
## Review记录
（无）
## 参考资料
- 后端：`core/core-backend/.../modify/controller/DatasetRowPermissionsController.java`、`DatasetRowPermissionsService.java`（CHG-013/CHG-015）
- 前端：`core/core-frontend/src/components/modify/shareComponent.vue`（CHG-FE-001）、[api.md](api.md)
