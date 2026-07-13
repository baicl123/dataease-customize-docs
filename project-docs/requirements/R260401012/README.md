---
需求编号: R260401012
任务名称: 数据源上传入口改为“上传到数据集市”并纳入菜单管理
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026-04-01
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
commit-id:
  - acb96360
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-FE-006
---
# R260401012 - 数据源上传入口改为“上传到数据集市”并纳入菜单管理
## 任务描述
来自腾讯文档的任务描述（原文）：
> 上传改为上传到数据集市，同时加入菜单管理
补充理解：原“上传”入口与“本地文件”复用同一权限码 `datasourceFile`，仅入口文案与默认路由不同。本需求将“上传”独立为“上传到数据集市”，使用独立权限码 `datasourceMart` 控制可见性，并在若依菜单管理（`sys_menu`）中新增对应权限点，使管理员可在菜单/权限体系中单独授权。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：feat：新功能
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
“上传”能力（Excel/CSV 上传到数据集市）原先挂靠在本地文件权限下，无法与“本地文件”区分授权。运营希望对“上传到数据集市”单独管控，需要在菜单管理中作为独立权限点出现，前端按新权限码 `datasourceMart` 控制入口显隐。
---
## 目标
- 前端入口文案由“上传”改为“上传到数据集市”（中/英/繁三语）；
- 前端 `UPLOAD` 类型数据源的权限校验由 `datasourceFile` 改为 `datasourceMart`；
- 后端通过 DDL 迁移在 `sys_menu` 新增权限点 `datasourceMart`，纳入菜单管理授权体系。
---
## 设计方案
- 前端三语 `locales` 的 `upload_entry` 文案改“上传到数据集市”；
- `DsTypeList.vue` 与 `form/index.vue` 中 `case 'UPLOAD'` 的 `vertifyAuth('datasourceFile')` 改为 `vertifyAuth('datasourceMart')`；
- 后端通过版本迁移脚本 `V2.10.1.6.20260409_ddl.sql` 向 `bi.sys_menu` 插入权限点（menu_id=2075，perms=`datasourceMart`）。
- 涉及原版文件：`core/core-frontend/src/locales/*`、`DsTypeList.vue`、`form/index.vue`、`db/migration/V2.10.1.6.20260409_ddl.sql`
---
## 数据库设计
通过 DDL 迁移新增菜单/权限点（种子数据，非结构变更）：
```sql
-- 来自 V2.10.1.6.20260409_ddl.sql（CSV 备注佐证）
INSERT INTO bi.sys_menu
  (menu_id, menu_name, parent_id, order_num, path, component, query, route_name,
   is_frame, is_cache, menu_type, visible, status, perms, icon, create_by,
   create_time, update_by, update_time, in_layout, auth, remark)
VALUES
  (2075, '上传到数据集市', 2005, 47, '', NULL, NULL, '',
   1, 0, 'F', '0', '0', 'datasourceMart', '', 'HDSsys',
   NULL, '', '', 1, 0, 'codrpt');
```
> 说明：`sys_menu` 表结构本身未变更，仅插入一条权限点记录，权限标识为 `datasourceMart`，父菜单 2005。
---
## API设计
无新增或变更接口。本需求未引入新的 Controller / Service 接口，仅调整前端权限码与菜单种子数据。
---
## 前端设计
- `core/core-frontend/src/locales/zh-CN.ts`：`upload_entry: '上传到数据集市'`
- `core/core-frontend/src/locales/en.ts`：`upload_entry: 'Upload to Data Market'`
- `core/core-frontend/src/locales/tw.ts`：`upload_entry: '上傳到資料集市'`
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`
  - 三处 `case 'UPLOAD'` 的 `vertifyAuth('datasourceFile')` → `vertifyAuth('datasourceMart')`
  - 注释同步更新为“按独立权限码控制”
- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`
  - `datasourceTree` 中 `case 'UPLOAD'` 的 `vertifyAuth('datasourceFile')` → `vertifyAuth('datasourceMart')`
---
## 后端设计
- 无 Java 代码改动；
- 数据库迁移脚本 `V2.10.1.6.20260409_ddl.sql` 新增 `sys_menu` 权限点 `datasourceMart`（menu_id=2075），使“上传到数据集市”可作为独立权限在菜单管理中授权。
---
## 实现记录
commit `acb96360`（上传改为上传到数据集市，同时加入菜单管理，作者 czl，+8/-8 行）：
- `core/core-frontend/src/locales/en.ts` / `tw.ts` / `zh-CN.ts`
  - `upload_entry` 文案由“上传/Upload/上傳”改为“上传到数据集市 / Upload to Data Market / 上傳到資料集市”。
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`
  - 三处 `UPLOAD` 分支权限码 `datasourceFile` → `datasourceMart`。
- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`
  - `UPLOAD` 分支权限码 `datasourceFile` → `datasourceMart`。
> 注：配套的 `sys_menu` 权限点 DDL 在独立迁移脚本 `V2.10.1.6.20260409_ddl.sql` 中，未包含在本 commit 内。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260401
- UAT（L6）：状态未单独记录
- 验收要点：无 `datasourceMart` 权限的用户看不到“上传到数据集市”入口；在若依菜单管理中可对 `datasourceMart` 单独授权；三语文案正确。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-006（datasource 前端入口/权限码）
---
