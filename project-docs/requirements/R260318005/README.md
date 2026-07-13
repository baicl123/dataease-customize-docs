---
需求编号: R260318005
任务名称: 修复Excel同步Oracle默认管理权限及更新权限覆盖问题
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026/3/18 14:59
开发跟进人: 陈泽林
测试跟进人: 董婉晴
投产日期: 2026年4月9日
commit-id:
  - b6d48f2d
updated: 2026-07-10
关联Change:
  - CHG-010
---
# R260318005 - 修复Excel同步Oracle默认管理权限及更新权限覆盖问题
## 任务描述
来自腾讯文档：用户上传 EXCEL 后，对此 EXCEL 拥有管理权限，对自主查询 oracle 数据源也是管理权限，应对自主查询只有查看权限，检查是否有更改其他人对自主查询数据源的权限。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：Excel 数据源同步到 Oracle 镜像时，原本会把“管理权限”一并同步过去，并可能在更新 Excel 权限时覆盖掉其他人对 Oracle 自主查询数据源已配置的（更高）授权等级。需要让 Oracle 镜像只同步表级规则、且默认仅授予查看权限，绝不提升或覆盖既有授权。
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
调整 Excel → Oracle 镜像的权限同步策略，核心原则：**Oracle 镜像只同步表规则，不同步查看/管理级别**。
- 同步模式由 `all_perm` 改为 `perm_tables`：仅覆盖当前 Excel 对应的表集合，不再把管理级别写进 Oracle 侧。
- 首次同步 Oracle 镜像时，授权明细统一降为查看权限（`normalizeOracleMirrorAuthDetails` 返回 0）。
- 若 Oracle 侧已存在该对象的授权记录，则**保留既有授权明细**，仅追加/替换表规则，避免把别人已提升的管理权限覆盖掉。
涉及模块：权限服务（`SysAuthDrShareServiceImpl`）。
接口设计：见 [api.md](api.md)（本需求无新增接口，仅内部授权逻辑变更）。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
---
## 数据库设计
无数据库结构变更（仅授权数据写入逻辑变化）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动。
---
## 后端设计
- `upsertExcelShareToOracle`：原调用 `buildMergedOracleMirrorShare(..., "all_perm")` 改为 `buildMergedOracleMirrorShare(..., "perm_tables")`；`upsertPermAuthByMode` 同样改用 `perm_tables`。
- `buildMergedOracleMirrorShare`：当 Oracle 侧已存在授权记录（`existing != null`）时，`oracleShare.setAuthDetails(existing.getAuthDetails())` 保留既有授权；仅当 `existing == null` 时调用 `normalizeOracleMirrorAuthDetails` 设为查看权限（0）。
- `cloneShare` 同步逻辑（`adaptShareTableRulesForOracle` 后）：若目标 Oracle 侧已存在该对象授权则保留，否则用 `normalizeOracleMirrorAuthDetails` 降为查看。
- 新增私有方法 `normalizeOracleMirrorAuthDetails(Integer)`：固定返回 `0`（查看权限），并加注释说明 Oracle 侧后续被人工提升为管理权限时，upsert 合并策略会保留既有更高权限，不会被这里覆盖。
---
## 实现记录
commit `b6d48f2d`：
- `SysAuthDrShareServiceImpl.java`：
  - `upsertExcelShareToOracle` 同步模式 `all_perm` → `perm_tables`。
  - `buildMergedOracleMirrorShare` 命中既有记录时保留 `existing.getAuthDetails()`。
  - share 克隆分支增加“已有则保留、无则降为查看”的授权明细处理。
  - 新增 `normalizeOracleMirrorAuthDetails` 返回 0（查看权限）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 董婉晴，测试完成日期 2026/4/9 11:01）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
