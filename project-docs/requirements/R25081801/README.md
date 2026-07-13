---
需求编号: R25081801
任务名称: 数据源新增 Hive(Hadoop) 类型
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2025/8/18 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-022
  - CHG-FE-006
  - CHG-FE-007
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R25081801 - 数据源新增 Hive(Hadoop) 类型
## 任务描述
来自腾讯文档：数据源增加 hadoop（即新增 Apache Hive 数据源类型；Hive 为构建于 Hadoop 之上的数据仓库）。
> ⚠️ **数据质量待核实**：本需求 CSV 未登记 commit id，无法走 `git show` 核对真实改动。以下内容基于源码关键词检索 + `` 文件→CHG 匹配推断，需人工复核。
- 腾讯文档行：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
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
新增一种数据源类型 “Hive（Apache Hive，运行于 Hadoop）”，纳入数据源类型目录（catalog=DL），使前端类型选择、后端类型枚举与连接处理均支持 Hive。
涉及模块：数据源前端类型定义（`option.ts` / `DsTypeList.vue`）、后端类型枚举（`type/Hive.java`）及连接 provider 体系。
接口设计：见 [api.md](api.md)（本需求无新增接口，新增数据源类型）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/form/option.ts`（CHG-FE-007；`type:'hive', name:'Apache Hive', catalog:'DL'`，约 126 行）
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`（CHG-FE-006；按 `typeList` 渲染类型并做权限过滤）
- `core/core-backend/src/main/java/io/dataease/datasource/type/Hive.java`（CHG-022；Hive 数据源类型枚举）
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；Hive 连接的校验/保存/获取等既有分支）
- 说明：Hive 走 Hadoop/Calcite 体系，`CalciteProvider.java` 中含 hadoop 相关引用（CHG-021b 相关），Hive 数据集/联合查询复用该引擎。
---
## 数据库设计
无新增表；`core_datasource` 的 `type` 字段新增取值 `hive`（既有枚举列扩展，待核实是否需要 DDL 变更）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `option.ts`：新增 Hive 类型定义（`type:'hive', name:'Apache Hive', catalog:'DL'`），进入 `typeList` 渲染。
- `DsTypeList.vue`：按 `typeList` 展示 Hive 类型，遵循既有权限过滤逻辑。
---
## 后端设计
- `type/Hive.java`：新增 Hive 数据源类型枚举（CHG-022）。
- `DatasourceServer`：Hive 的校验/保存/连接获取等复用既有数据源处理分支（CHG-021a~e）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `option.ts`：Hive 类型定义（CHG-FE-007）。
- `DsTypeList.vue`：Hive 类型展示（CHG-FE-006）。
- `type/Hive.java`：Hive 类型枚举（CHG-022）。
- `DatasourceServer.java`：Hive 连接处理（CHG-021a~e）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充）
- UAT（L6）：（待补充）
---
## Review 记录
（待补充，本需求不单独生成 review.md）
---
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
