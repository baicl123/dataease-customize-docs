---
需求编号: R260320009
任务名称: 字段支持自定义精度与浮点数
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/24 0:00
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - 4188abbe
updated: 2026-07-10
关联Change:
  - CHG-020
  - CHG-FE-META
---
# R260320009 - 字段支持自定义精度与浮点数
## 任务描述
来自腾讯文档：字段支持自定义精度和浮点数。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 需求背景：原 Excel 数值字段写库时被硬编码为 `bigint` / `decimal(27,8)`（H2）或 `NUMBER(19,0)` / `NUMBER(27,8)`（Oracle），无法表达用户需要的自定义精度，也不能正确承接带小数位的浮点字段。本需求让建表列定义读取字段配置中的 `precision` / `scale`，支持自定义精度与浮点。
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
在 `H2EngineProvider` 与 `OracleEngineProvider` 生成建表列定义时，整数/小数类型改为读取 `TableField` 的 `precision` / `scale`，并提供归一化兜底：
- `buildDecimalType(tableField, defaultPrecision, defaultScale)` → `DECIMAL(precision, scale)`
- `buildNumberType(tableField, defaultPrecision, defaultScale)` → `NUMBER(precision, scale)`
- `normalizePrecision`：`precision ≤ 0` 用默认值，且 `min(precision, 38)`（避免超长精度）。
- `normalizeScale`：`scale < 0` 用默认值，`min(scale, precision)`（小数位不超过精度）。
- 旧数据或前端未传精度时沿用历史默认值，避免升级后建表结果突变。
涉及模块：引擎 Provider（`H2EngineProvider` / `OracleEngineProvider`）、国际化。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（侵入核心类）：
- `core/core-backend/src/main/java/io/dataease/datasource/provider/H2EngineProvider.java`
- `core/core-backend/src/main/java/io/dataease/datasource/provider/OracleEngineProvider.java`
---
## 数据库设计
无数据库结构变更（仅建表列类型定义逻辑变化）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- 国际化（FE-META）新增：
  - `field_precision`（精度）、`field_scale`（小数位）
  - `number_precision_required`（数值字段必须设置精度）
  - `number_scale_invalid`（小数位不能大于精度）
  - `must_be_met_the_table_name` 提示改为“必须以中文或字母开头，并且只能包含中文、字母、数字、下划线”（与表名支持中文一致）。
---
## 后端设计
- `H2EngineProvider`：
  - case 2（整数）由 `bigint` 改为 `buildDecimalType(tableField, 19, 0)`。
  - case 3（小数）由 `decimal(27,8)` 改为 `buildDecimalType(tableField, 27, 8)`。
  - 新增 `buildDecimalType` / `normalizePrecision` / `normalizeScale`。
- `OracleEngineProvider`：
  - case 2 由 `NUMBER(19,0)` 改为 `buildNumberType(tableField, 19, 0)`。
  - case 3 由 `NUMBER(27,8)` 改为 `buildNumberType(tableField, 27, 8)`。
  - 新增 `buildNumberType` / `normalizePrecision` / `normalizeScale`。
---
## 实现记录
commit `4188abbe`：
- `H2EngineProvider.java`：整数/小数列改为 `buildDecimalType`（读取 precision/scale，归一化 ≤38 / ≤precision）。
- `OracleEngineProvider.java`：整数/小数列改为 `buildNumberType`（同上）。
- locales（en-US/en/tw/zh-CN）：新增精度/小数位相关键，并放开表名命名提示中的中文支持。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：已完成（测试跟进人 刘兴娟，测试完成日期 2026/4/8 18:00）
- UAT（L6）：已完成
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
