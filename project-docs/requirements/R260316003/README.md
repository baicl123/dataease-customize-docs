---
需求编号: R260316003
任务名称: 数据集行列权限独立授权（不挂用户到数据集）
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2026/3/16 14:58
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - 20a64cfd
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-009
  - CHG-014
  - CHG-FE-001
  - CHG-FE-META
---
# R260316003 - 数据集行列权限独立授权（不挂用户到数据集）
## 任务描述
文件夹下数据集的行列权限设置可新增授权对象。
场景：用户 A 有仪表板权限，还需要给他设置行列权限，但是**不想给他看到数据集**（即只配置行/列权限，而不在 `sys_auth` 资源授权表里给该用户挂上数据集的查看/管理授权）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
将「行列权限授权对象」与「数据集资源授权」解耦：新增独立的「行列权限对象」管理能力，其数据来源是**行权限表 + 列权限表**的并集，而不是 `sys_auth` 资源授权表。这样给某用户单独配置行/列权限时，不会在资源授权主链路里把该用户挂到数据集上（从而不会让其看到数据集）。
核心改动：
- 新增查询/删除接口，直接基于行权限表与列权限表操作，不涉及 `sys_auth` 资源授权记录。
- 前端「行列权限对象」弹窗可分页查看当前数据集下「已配置过行/列权限」的对象，并支持单独增删。
- `SysAuthShare` 领域对象扩展聚合字段（`hasRowPermission`/`hasColumnPermission`/`datasetId`/`keyword`）与手动分页 `getOffset()`，供列表展示与分页。
涉及原版文件：
- `core/core-backend/src/main/java/io/dataease/modify/controller/DatasetRowPermissionsController.java`
- `core/core-backend/src/main/java/io/dataease/modify/domain/SysAuthShare.java`
- `core/core-backend/src/main/java/io/dataease/modify/mapper/DataSetRowPermissionsMapper.java`
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/DatasetRowPermissionsService.java`
- `core/core-backend/src/main/resources/mybatis/DataSetRowPermissionsMapper.xml`
- `core/core-frontend/src/components/modify/shareComponent.vue`
- `core/core-frontend/src/locales/{en-US,en,tw,zh-CN}.ts`
---
## 数据库设计
无新建表，复用既有行权限表与列权限表；查询走 UNION 聚合（行权限表 ∪ 列权限表）并标注每个对象是否有行/列权限。
---
## API设计
新增两个接口（详见 [api.md](api.md)）：
- `GET /datasetRowPermissions/listPermissionTargets`：分页查询当前数据集下「已配置过行权限或列权限」的对象列表（来源为行/列权限表，非资源授权表），返回 `rows` + `total`，并带 `hasRowPermission`/`hasColumnPermission` 聚合状态。
- `POST /datasetRowPermissions/deletePermissionTarget`：删除指定对象在当前数据集上的**全部行权限与列权限**（不影响 `sys_auth` 资源授权）。
---
## 前端设计
`shareComponent.vue`（行列权限配置组件）新增「行列权限对象」管理弹窗：
- 调用 `listPermissionTargets` 分页展示已授权对象，带关键字搜索（账号/姓名/部门/岗位/类型中文名）。
- 展示每个对象「仅行权限 / 仅列权限 / 同时存在」状态（基于 `hasRowPermission`/`hasColumnPermission`）。
- 支持对单个对象删除其全部行/列权限（调用 `deletePermissionTarget`）。
- 多语言：新增 en-US（50 处）、en、tw、zh-CN 文案。
---
## 后端设计
- `DatasetRowPermissionsController`：改为 `extends BaseController`；新增 `listPermissionTargets`（GET）与 `deletePermissionTarget`（POST）。
- `SysAuthShare` 领域对象：新增 `hasRowPermission`/`hasColumnPermission`/`datasetId`/`keyword` 字段及 getter/setter；新增 `getOffset()` 计算手工分页偏移（`LIMIT offset, size`）。
- `DataSetRowPermissionsMapper`：新增 `selectPermissionTargets(SysAuthShare)` 与 `countPermissionTargets(SysAuthShare)`。
- `DatasetRowPermissionsService`：新增 `listPermissionTargets` / `countPermissionTargets` / `deletePermissionTarget`；注入 `DataSetColumnPermissionsMapper`。
- `DataSetRowPermissionsMapper.xml`：新增 UNION 查询 SQL（行权限 + 列权限聚合，keyword 下推，手动分页）。
---
## 实现记录
commit `20a64cfd`（主题：单独加行列权限授权，不挂用户到数据集，作者 czl，2026-03-25）：
- `DatasetRowPermissionsController.java`：`extends BaseController`；新增 `listPermissionTargets` / `deletePermissionTarget`。
- `SysAuthShare.java`：新增 `hasRowPermission`/`hasColumnPermission`/`datasetId`/`keyword`/`getOffset()`。
- `DataSetRowPermissionsMapper.java`：新增 `selectPermissionTargets` / `countPermissionTargets`。
- `DatasetRowPermissionsService.java`：新增三个方法，注入 `DataSetColumnPermissionsMapper`。
- `DataSetRowPermissionsMapper.xml`：新增 UNION 聚合 SQL（104 行）。
- `shareComponent.vue`：新增「行列权限对象」弹窗（306 行改动）。
- `locales/{en-US,en,tw,zh-CN}.ts`：新增多语言文案。
关键代码（Controller 新增接口）：
```java
@GetMapping("/listPermissionTargets")
public TableDataInfo listPermissionTargets(SysAuthShare query) {
    TableDataInfo t = new TableDataInfo();
    t.setRows(datasetRowPermissionsService.listPermissionTargets(query));
    t.setTotal(datasetRowPermissionsService.countPermissionTargets(query));
    return t;
}
@PostMapping("/deletePermissionTarget")
public int deletePermissionTarget(@RequestBody DataSetRowPermissionsTreeDTO dto) {
    return datasetRowPermissionsService.deletePermissionTarget(dto);
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/25 14:56。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-009 / CHG-014 / CHG-FE-001 / CHG-FE-META
---
