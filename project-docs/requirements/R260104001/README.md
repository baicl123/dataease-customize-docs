---
需求编号: R260104001
任务名称: 修复hive获取字段PARTITIONED BY出现空行问题
任务状态: 已投产
系统: BI
功能模块: 数据集
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/1/4 16:58
开发跟进人: 陈泽林
测试跟进人: 
commit-id: [c9a2b630]
投产日期: 2026/1/22
updated: 2026-07-13
关联Change: []
---
## 任务描述
在 DataEase 中对 Hive 数据源获取字段清单时，若表存在 PARTITIONED BY 分区列，`DESCRIBE` 语句返回结果中会夹杂空行或标题行（如 `# Partition Information`、`# col_name` 等），导致字段清单出现空行、字段类型/注释解析异常，影响数据集建模。
## 背景
Hive 的 `DESCRIBE table` 在含分区列时，返回结果分为「普通列区」与「分区列区」，分区区前有 `#` 开头的标题行，且分区列描述行有时存在空行。旧的 `CalciteProvider.getTableFieldDesc` 未对空行/标题行做过滤，把空字符串当作列名写入字段清单，产生空行字段；同时注释列为空时未兜底，字段名称置空。
## 目标
- 跳过 Hive DESCRIBE 的空行与 `#` 标题行，不再生成空字段。
- 对空类型列默认 STRING，对空注释列回退使用列名，保证字段清单完整可用。
## 设计方案
在字段解析入口（`CalciteProvider.getTableFieldDesc`）做空值/标题行防护，返回 `null` 由调用方（`CalciteProvider` 字段遍历处）跳过；并对类型、注释列做空值兜底。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更接口（仅后端字段解析逻辑调整）。
## 前端设计
无前端改动。
## 后端设计
文件：`core/core-backend/src/main/java/io/dataease/datasource/provider/CalciteProvider.java`
1. 字段遍历处（`while (resultSet.next())` 内调用 `getTableFieldDesc` 后）增加判空：
   ```java
   TableField tableFieldDesc = getTableFieldDesc(datasourceRequest, resultSet, 3, tableTypeMap);
   // 跳过空行（Hive DESCRIBE分区列可能出现的空行）
   if (tableFieldDesc == null) {
       continue;
   }
   ```
2. `getTableFieldDesc` 方法改造：
   - 读取 `originName = resultSet.getString(1)`；若为 `null` 或空白，直接 `return null`（空行）。
   - 若数据源类型为 `hive` 且 `originName` 以 `#` 开头（标题行），`return null`（仅对 Hive 生效，避免误伤其他库合法字段名）。
   - 类型列 `typeStr` 为空时默认 `STRING`。
   - 注释列 `comment` 为空或异常时，回退使用 `originName` 作为字段 `name`。
## 实现记录
- 关联 commit：`c9a2b630`（已 `git show` 验证完整 diff）。
- 关联 Change（源码核实推断）：CHG-020（CalciteProvider 字段解析）。
## 测试与验收
- Hive 表含 PARTITIONED BY 分区列时，字段清单不再出现空行。
- 分区列字段名、类型、注释解析正常（注释为空时以列名兜底）。
- 非 Hive 数据源（MySQL、Oracle 等）字段解析不受影响。
## Review记录
## 参考资料
- 源码：`core/core-backend/src/main/java/io/dataease/datasource/provider/CalciteProvider.java`
