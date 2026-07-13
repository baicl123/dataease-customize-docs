# R260204003 API 设计

> 列权限校验忽略大小写并支持别名还原（commit `f2a6d090`）

## 接口变更说明

本需求不新增或变更对外接口，仅修改后端列权限校验（`SysUserServiceImpl.vertifyColumns`）的内部判定逻辑。

## 行为变化

1. **大小写不敏感**：权限判定由精确 `Set.contains` 改为 `hasColumnPermissionIgnoreCase`（精确匹配优先，否则忽略大小写匹配）。
2. **别名还原**：待校验列在加入集合前先经 `resolveAliasToOriginalColumn` 还原为原始列名（基于 `AnalysisUtils.getMirror()` 别名映射），并去掉表前缀；复杂表达式（含 `select`/`(`/`case`）返回 null 表示不校验。

## 新增方法（均为 private）

- `hasColumnPermissionIgnoreCase(String columnName, Set<String> authorizedColumnSet)`
- `resolveAliasToOriginalColumn(String columnName)`

受影响的上游接口（列权限校验）包括数据集预览、SQL 数据集查询等所有经 `vertifyColumns` 的路径，行为对外不变，仅校验更宽容、更准确。
