# R260318005 API 设计

> 修复Excel同步Oracle默认管理权限及更新权限覆盖问题（commit `b6d48f2d`）

## 接口变更说明

本需求**未新增或变更**任何 HTTP 接口，仅调整 `SysAuthDrShareServiceImpl` 内部 Excel → Oracle 镜像的授权同步逻辑。

### 受影响内部链路（无接口变化）

- `upsertExcelShareToOracle`：同步模式由 `all_perm` 改为 `perm_tables`，Oracle 镜像只同步表级规则，不同步查看/管理级别。
- `buildMergedOracleMirrorShare`：命中既有 Oracle 授权记录时保留其 `authDetails`，不覆盖他人已配置的更高权限。
- 新增私有方法 `normalizeOracleMirrorAuthDetails`：首次同步 Oracle 镜像时授权明细固定为查看权限（0）。
- 影响范围：Excel 数据源同步/更新权限时，对 Oracle 自主查询镜像的授权写入行为；不改变对外 API 契约。

