---
需求编号: R260204003
任务名称: 列权限校验忽略大小写并支持别名还原
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/2/4 16:50
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - f2a6d090
投产日期: 2026年2月5日
updated: 2026-07-10
关联Change:
  - CHG-007b
---
# R260204003 - 列权限校验忽略大小写并支持别名还原
## 任务描述
数据源列权限校验时忽略大小写，以及重命名（别名）的列不进行校验（按原始列名校验）。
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
列权限校验入口 `SysUserServiceImpl.vertifyColumns` 在判定「实际需要的列」时存在两个问题：
1. **大小写敏感**：原逻辑用 `authorizedColumnSet.contains(field)` 精确匹配，当请求列名与授权列名仅大小写不同时会被误判为无权限。
2. **别名未还原**：SQL 中 `SELECT id AS dddd FROM area` 这类带别名的列，权限校验应基于原始列 `id` 而非别名 `dddd`，原逻辑直接拿别名去匹配会误判。
方案：
- 新增 `hasColumnPermissionIgnoreCase(field, authorizedColumnSet)`：先精确匹配，再忽略大小写匹配（遍历授权集比较 `toLowerCase()`）。
- 新增 `resolveAliasToOriginalColumn(columnName)`：通过 `AnalysisUtils.getMirror()` 获取别名→原列映射；先去掉表前缀（如 `ttt.id` → `id`），再查 mirror；命中则返回原始列（含表前缀时只取列名）；若映射值为子查询/含 `(`/`select`/`case` 的复杂表达式则返回 null（不校验）；非别名则返回去前缀后的列名。
- `vertifyColumns` 中两处「普通列名直接添加」改为：先 `resolveAliasToOriginalColumn` 还原，再将还原结果加入待校验集合；最终过滤由 `contains` 改为 `hasColumnPermissionIgnoreCase`。
涉及原版文件（侵入权限核心类）：
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysUserServiceImpl.java`
---
## 数据库设计
无数据库变更。
---
## API设计
无新增/变更接口，仅后端列权限校验逻辑变化。详见 [api.md](api.md)。
---
## 前端设计
无前端代码变更。
---
## 后端设计
- `SysUserServiceImpl.vertifyColumns`：待校验列集合构建处调用 `resolveAliasToOriginalColumn`；权限判定过滤改为 `hasColumnPermissionIgnoreCase`。
- 新增 `hasColumnPermissionIgnoreCase(String, Set<String>)`：精确匹配优先，否则忽略大小写匹配。
- 新增 `resolveAliasToOriginalColumn(String)`：基于 `AnalysisUtils.getMirror()` 还原别名到原列，去掉表前缀，复杂表达式返回 null。
---
## 实现记录
commit `f2a6d090`（主题：列权限校验时忽略大小写，以及别名校验时候校验为原本名称，作者 czl，2026-02-04）：
- `SysUserServiceImpl.java`：
  - `vertifyColumns` 两处待校验列构建改为先 `resolveAliasToOriginalColumn` 还原；过滤条件由 `!authorizedColumnSet.contains(field)` 改为 `!hasColumnPermissionIgnoreCase(field, authorizedColumnSet)`。
  - 新增 `hasColumnPermissionIgnoreCase` 与 `resolveAliasToOriginalColumn`。
关键代码：
```java
private boolean hasColumnPermissionIgnoreCase(String columnName, Set<String> authorizedColumnSet) {
    if (columnName == null || authorizedColumnSet == null || authorizedColumnSet.isEmpty()) return false;
    if (authorizedColumnSet.contains(columnName)) return true;
    String lowerColumnName = columnName.toLowerCase();
    for (String authorizedColumn : authorizedColumnSet) {
        if (authorizedColumn != null && authorizedColumn.toLowerCase().equals(lowerColumnName)) return true;
    }
    return false;
}
private String resolveAliasToOriginalColumn(String columnName) {
    // 去表前缀 ttt.id -> id
    String actualColumnName = columnName.contains(".") ? columnName.substring(columnName.lastIndexOf(".") + 1) : columnName;
    HashMap<String, String> mirror = io.dataease.modify.utils.AnalysisUtils.getMirror();
    if (mirror == null || mirror.isEmpty()) return actualColumnName;
    String originalColumn = mirror.get(actualColumnName);
    if (originalColumn != null) {
        if (originalColumn.contains(".")) return originalColumn.substring(originalColumn.indexOf(".") + 1);
        if (originalColumn.toLowerCase().contains("select") || originalColumn.contains("(") || originalColumn.toLowerCase().contains("case")) return null;
        return originalColumn;
    }
    return actualColumnName;
}
```
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：测试跟进人 董婉晴，测试状态 已完成，测试完成日期 2026/3/5 9:50。
- UAT（L6）：（待补充）
---
## Review 记录
（Agent 不生成 Review 内容，留空待人工补充）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-007b
---
