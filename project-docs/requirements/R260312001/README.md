---
需求编号: R260312001
任务名称: 修复数据源查看/管理权限设置（Excel 权限不同步 Oracle）
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/12 10:25
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - a3f3e543
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-010
---
# R260312001 - 修复数据源查看/管理权限设置（Excel 权限不同步 Oracle）
## 任务描述
在数据源给拥有查看权限的用户设置为管理权限设置不成功。
**⚠️ 源码即真理补充说明**：实际提交 `a3f3e543`（主题「修复 excel 设置权限会同步到 oracle 问题，以及修复 excel 没法设置权限问题」）包含两处改动——（1）管理/编辑权限覆盖策略；（2）Excel 权限不再同步到 Oracle 存储。CSV 描述主要对应第（1）点。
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
在 `SysAuthDrShareServiceImpl` 的数据源权限保存逻辑中修复两类问题：
1. **编辑/管理权限被「只升不降」合并策略吞掉**：原 `upsertPermAuthByMode` 在 `edit_perm`/`all_perm` 模式下，用 `mergeAuthDetails(existing, share)` 合并权限明细，该合并策略只升不降，导致把某用户从「查看」改为「管理」时，新选的 `authDetails` 未被采用、界面显示设置「不成功」。改为直接以本次提交值为准：`authDetails = share.getAuthDetails()`。
2. **Excel 权限误同步到 Oracle 存储**：原 `updateExcelPermission`（编辑/管理权限更新）在更新 DataEase 资源级授权之外，还构建 Oracle 镜像 share 并 `upsertPermAuthByMode` 写入 Excel 对应的 Oracle 存储。删除这段同步逻辑——编辑/管理属于 DataEase 资源级授权，不应落到 Excel 的 Oracle 存储。
涉及原版文件（侵入权限核心类）：
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`
---
## 数据库设计
无数据库变更（仅权限明细取值逻辑与同步行为变化）。
---
## API设计
无新增/变更接口，仅后端保存权限时的取值与同步逻辑变化。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `upsertPermAuthByMode(..., "edit_perm" | "all_perm")`：`authDetails = share.getAuthDetails();`（以本次选择覆盖，不再 `mergeAuthDetails`）。
- `updateExcelPermission`（编辑/管理权限更新路径）：移除 `resolveOracleDatasourceIdForExcelOrThrow` + `buildMergedOracleMirrorShare` + 对 Oracle 镜像 `upsertPermAuthByMode` 的调用，仅保留 `upsertPermAuthByMode(dataResourceId, sysAuthDrShare, "edit_perm")`。
---
## 实现记录
commit `a3f3e543`（主题：修复 excel 设置权限会同步到 oracle 问题，以及修复 excel 没法设置权限问题，作者 czl，2026-03-12）：
- `SysAuthDrShareServiceImpl.java`：
  - `upsertPermAuthByMode` 中 `edit_perm`/`all_perm`：`authDetails = share.getAuthDetails();`（注释明确「编辑/查看/管理权限更新应以本次选择值为准，不能沿用新增授权时的只升不降合并策略」）。
  - `updateExcelPermission`：删除 Excel→Oracle 镜像权限同步，仅更新 DataEase 资源级授权。
关键代码：
```java
if ("edit_perm".equals(mode) || "all_perm".equals(mode)) {
    // 编辑/查看/管理权限更新应以本次选择值为准，不能沿用新增授权时的“只升不降”合并策略。
    authDetails = share.getAuthDetails();
}
// updateExcelPermission 中：
// 编辑/管理权限属于 DataEase 资源级授权，不同步到 Excel 对应的 Oracle 存储。
return upsertPermAuthByMode(dataResourceId, sysAuthDrShare, "edit_perm");
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/12 17:05。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-010
---
