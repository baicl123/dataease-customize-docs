---
需求编号: R25111001
任务名称: 修复自定义SQL因别名重名导致栈溢出
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: bug
优先级: 3
登记人: 董婉晴
登记日期: 2025-11-10
开发跟进人: 陈泽林
测试跟进人: （未记录）
commit-id:
  - e61a97a1
投产日期: 2026-01-08
updated: 2026-07-10
关联Change:
  - CHG-017
  - CHG-SQLLINEAGE
---
# R25111001 - 修复自定义SQL因别名重名导致栈溢出
## 任务描述
能刷新出数据，但是点击自定义sql会报错。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25111001；登记人 董婉晴，登记日期 2025-11-10，投产日期 2026-01-08。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 5 星（CSV 原始为 ☆☆☆☆☆，按模板归一为 3）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：自定义 SQL 中当表别名出现重名/自指/互指时，原递归解析会无限递归触发栈溢出，导致点击自定义 SQL 报错。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
总体设计：修复 SQL 表名解析两处问题——(a) 调用 `analyseWithDatasetManager` 时误传变量 `s`（应为 `sql`）；(b) 将 `resolveToRealTableName` 由递归改为带环检测的迭代实现，从根本上消除别名环导致的栈溢出。
涉及模块：SQL 管理 `DatasetSQLManage.java`、SQL 血缘解析 `AnalysisUtils.java`。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DatasetSQLManage.java` / `AnalysisUtils.java`（后端 SQL 解析）
---
## 数据库设计
无数据库变更。
---
## API设计
无新增接口。。
---
## 前端设计
无前端代码改动。
---
## 后端设计
修改（commit `e61a97a1`）：
- `DatasetSQLManage.java`：`AnalysisUtils.analyseWithDatasetManager(s, ...)` 修正为 `analyseWithDatasetManager(sql, ...)`（传错变量名）。
- `AnalysisUtils.java`：`resolveToRealTableName` 由递归改为迭代：引入 `visited` 集合与 `MAX_DEPTH=256` 深度上限，遇别名环（`aliasTo.equals(current)` 自别名）或超深即返回 `null`，避免 `StackOverflowError`。
---
## 实现记录
commit `e61a97a1`（Author: czl(陈泽林)，2025-11-21，说明「修复as重名栈溢出问题」）**已验证存在于代码仓**。
改动文件（2 个，+40/-23）：
- `core/core-backend/.../dataset/manage/DatasetSQLManage.java`（+1/-1）：修正 `analyseWithDatasetManager` 实参。
- `core/core-backend/.../modify/utils/AnalysisUtils.java`（+39/-22）：`resolveToRealTableName` 重写为防环迭代版。
关联变更（已投产）：
- `DatasetSQLManage.java` → **CHG-017**（数据集 SQL 管理）
- `AnalysisUtils.java` → **CHG-SQLLINEAGE**（SQL 血缘/解析工具）
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
