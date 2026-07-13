---
需求编号: R260309004
任务名称: Excel 数据源授权不再在 Oracle 侧授权
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/10 14:49
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - 6f56b772
updated: 2026-07-13
关联Change:
  - CHG-010
---
# R260309004 - Excel 数据源授权不再在 Oracle 侧授权
## 任务描述
Excel 数据源授权的时候，会在 Oracle 侧也进行权限授权（不应如此）。需改为仅 DataEase 资源级授权，不同步到 Oracle；并补充相应 `sys_config` 配置项（Excel 数据源、Excel 数据源 Schema、是否启用 Excel 数据源级缓存清理）。
## 背景
原 Excel 数据源授权会额外在 Oracle 存储侧镜像授权，导致权限越界。与 R260309002（commit `a3f3e543`，已投产）同源修复：`SysAuthDrShareServiceImpl` 的 `edit_perm` 不再同步 Oracle 镜像。本需求同时登记了 3 条 `sys_config` 初始化数据（Excel 数据源/Schema/缓存清理开关）。
## 目标
- Excel 数据源授权仅 DataEase 侧，不同步 Oracle。
- 初始化 `sys_config`：Excel 数据源（`excel.datasourceId`）、Excel 数据源 Schema（`excel.schema`）、是否启用 Excel 数据源级缓存清理（`excel.cache.enabled`）。
> ⚠️ **数据质量待核实**：CSV 登记的 commit `6f56b772` 在代码仓库中不存在（`git cat-file` 返回 Not a valid object name），无法 `git show` 核实；以下基于与 R260309002 同源实现及 `sys_config` 备注推断。
## 数据库设计
`sys_config` 初始化数据（来自需求备注）：
```sql
INSERT INTO sys_config (config_id,config_name,config_key,config_value,config_type,create_by,create_time,update_by,update_time,remark) VALUES (24,'Excel数据源','excel.datasourceId','1225865847621423104','Y','admin','2025-02-25 01:36:42','',NULL,'Excel数据源');
INSERT INTO sys_config (config_id, config_name, config_key, config_value, config_type, create_by, create_time, update_by, update_time, remark) VALUES (25,'Excel数据源Schema','excel.schema','TEST','Y','admin','2025-02-25 01:36:42','',NULL,'Excel数据源Schema');
INSERT INTO sys_config (config_id, config_name, config_key, config_value, config_type, create_by, create_time, update_by, update_time, remark) VALUES(26, '是否启用Excel数据源级缓存清理', 'excel.cache.enabled', 'true', 'Y', 'admin', '2025-02-25 01:36:42', '', NULL, '是否需要清除Excel数据源缓存,按数据源维度,默认开启schema维度');
```
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
无前端逻辑变更。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010）
- `edit_perm` 更新仅 `upsertPermAuthByMode(dataResourceId, …, "edit_perm")`，不再 `resolveOracleDatasourceIdForExcelOrThrow` / `buildMergedOracleMirrorShare`（详见 R260309002）。
## 实现记录
> 无 commit 可核对，以下基于与 R260309002 同源实现推断（待核实）：
- 授权更新移除 Oracle 镜像同步分支；`sys_config` 三条 Excel 相关配置由初始化脚本写入。
## 测试与验收
- Excel 数据源授权：仅 DataEase 侧生效，Oracle 侧无镜像授权。
- `sys_config` 中 `excel.datasourceId`/`excel.schema`/`excel.cache.enabled` 正确初始化。
- 详见 R260309002 的验收项。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 关联需求：R260309002（同批 Excel 权限修复）
- 源码：`core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
