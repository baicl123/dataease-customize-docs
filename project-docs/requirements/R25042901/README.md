---
需求编号: R25042901
任务名称: 删除/保存数据源补充操作日志
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 日志优化
优先级: 5
登记人: 唐柏蔚
登记日期: 2025/4/29 0:00
开发跟进人: 陈泽林
测试跟进人: ""
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
---
# R25042901 - 删除/保存数据源补充操作日志
## 任务描述
来自腾讯文档：删除&保存成功数据源时，后台无操作日志，需增加。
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
为数据源“保存/删除”等关键操作补齐后台操作日志，便于审计与排障。基于 DataEase 的 `@Log` AOP 操作日志框架，在 `DatasourceServer` 的保存、更新、删除、移动、重命名、创建文件夹等方法上补齐/确认 `@Log` 注解，并在相关分支补充 `log.info/error`。
涉及模块：数据源后端（`DatasourceServer`）。
接口设计：见 [api.md](api.md)（本需求无新增接口，仅为操作日志增强）。
涉及原版文件（基于源码检索推断）：
- `core/core-backend/src/main/java/io/dataease/datasource/server/DatasourceServer.java`（CHG-021a~e；`@Log` 见 504 保存、743 更新、1028 删除、327 移动、424 重命名、447 创建文件夹；`log.info/error` 见 495/498 文件夹权限、694/697 数据源权限、722/735/740 Excel 文件删除）
---
## 数据库设计
无数据库结构变更（操作日志落库由 DataEase `@Log` 框架既有表承载，待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
无前端改动（后端操作日志增强）。
---
## 后端设计
- `DatasourceServer`：保存/删除等操作经 `@Log` 注解记录操作日志（`title="数据源"`，`businessType` 区分 CREATE/UPDATE/DELETE 等）；关键分支补充 `log.info/error`（如权限插入、Excel 文件删除）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `DatasourceServer.java`：保存/删除等方法的 `@Log` 注解与 `log.info/error` 日志点（CHG-021a~e）。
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
