---
需求编号: R251226002
任务名称: 移动资源时保留操作者本人的表/列/行权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
  - 数据集
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2025/12/26 18:03
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - e2883c005
投产日期: 2026年1月22日
updated: 2026-07-10
关联Change:
  - CHG-009
  - CHG-010
  - CHG-013
  - CHG-014
  - CHG-015
  - CHG-018
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R251226002 - 移动资源时保留操作者本人的表/列/行权限
## 任务描述
（分支类型：feat 新功能）移动的时候，操作者本人的表权限、列权限、行权限都不要改动。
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
移动资源（数据集/数据源）时，原先在移动逻辑中会调用 `deleteAllAuth(id)` 删除该节点全部授权（表/列/行权限），导致移动后操作者自身权限也一并丢失。本次改造将删除授权的方法改为携带当前操作者 userId，仅删除"其他用户"对该资源的授权，保留操作者本人的表权限、列权限、行权限，使移动操作不再破坏授权人的权限。
涉及模块：
- 后端：资源树服务 `DatasetTreeServer` / `DatasourceServer`、权限服务与 Mapper（表/列/行权限、授权分享）。
涉及原版文件：见"实现记录"中的 13 个文件（均侵入核心权限/树服务）。
---
## 数据库设计
无数据库结构变更。权限数据仍存于 `sys_auth_*` / `core_dataset_*_permission` 等既有表，仅调整删除逻辑。
---
## API设计
无新增/修改对外 API。改动在资源树移动与权限删除的内部服务逻辑。
。
---
## 前端设计
无前端变更。
---
## 后端设计
核心改造：权限删除入口方法 `deleteAllAuth` 增加操作者 userId 参数，删除时排除该 userId 的授权记录，从而保留操作者本人的表/列/行权限。相关 Server / Service / Mapper / XML 同步透传 userId 并调整过滤条件。
---
## 实现记录
commit `e2883c005`（"移动的时候保留操作者本人的表权限、列权限、行权限"），共 13 个文件：
- `core/core-backend/.../dataset/server/DatasetTreeServer.java`（CHG-018）：
  - 移动判断 `!Objects.equals(originalPid, pid)` 内，取当前用户 `userId = AuthUtils.getUser().getUserId()`；`sysAuthShareService.deleteAllAuth(datasetNodeDTO.getId())` → `deleteAllAuth(datasetNodeDTO.getId(), userId)`。
- `core/core-backend/.../datasource/server/DatasourceServer.java`（CHG-021a~e）：
  - 数据源移动/删除权限处理同步传入操作者 userId，保留本人授权。
- `core/core-backend/.../modify/mapper/DataSetColumnPermissionsMapper.java` + `.xml`（CHG-013）：
  - 列权限删除/复制逻辑按 userId 过滤，保留操作者列权限。
- `core/core-backend/.../modify/mapper/DataSetRowPermissionsMapper.java` + `.xml`（CHG-014）：
  - 行权限删除/复制逻辑按 userId 过滤，保留操作者行权限。
- `core/core-backend/.../modify/mapper/SysAuthDrShareMapper.java` + `.xml` + `.../service/impl/SysAuthDrShareServiceImpl.java`（CHG-010）：
  - 直接角色(dr)授权删除保留操作者本人记录。
- `core/core-backend/.../modify/mapper/SysAuthShareMapper.java` + `.xml` + `.../service/impl/SysAuthShareService.java`（CHG-009）：
  - 授权删除/复制逻辑按 userId 保留操作者。
- `core/core-backend/.../service/impl/DatasetColumnPermissionsService.java`（CHG-013;CHG-015）、`DatasetRowPermissionsService.java`（CHG-014）：
  - 列/行权限服务适配 userId 透传。
源码核实：当前 `DatasetTreeServer` 移动逻辑已使用 `deleteAllAuth(id, userId)`；其余权限 Service/Mapper 均已透传操作者 userId，移动后本人表/列/行权限得以保留。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260112）
- UAT（L6）：已完成（2026/1/20 10:25）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
