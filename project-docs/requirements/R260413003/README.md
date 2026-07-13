---
需求编号: R260413003
任务名称: 数据源
任务状态: 待投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 3
登记人: 陈泽林
登记日期: 2026/4/14 10:42
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 
commit-id:
  - f4375ba2
关联Change:
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-FE-007
推断Change:
  - CHG-020
  - CHG-021a
  - CHG-021b
  - CHG-021c
  - CHG-021d
  - CHG-021e
  - CHG-022
  - CHG-023
  - CHG-024
  - CHG-025
updated: 2026-07-10
---
# R260413003 - 数据源
## 任务描述
修复原先的h2上传的excel，替换丢失小数位问题
## 来源与元数据
- 腾讯文档：[数据查询系统-事项跟踪](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)（sheet: todo）
- 系统：BI
- 功能模块：数据源
- 任务分类：bug
- 优先级：3（文档优先级列恒为 0，无实际分级，统一置默认 3）
- 登记人：陈泽林 ｜ 登记日期：2026/4/14 10:42
- 投产版本号：- ｜ 投产日期：-
- 开发跟进人：陈泽林（已完成）｜ 测试跟进人：刘兴娟（已完成）
- commit-id：f4375ba2
## 代码关联（交叉核对）
- **硬匹配（commit 实证）**：CHG-021a, CHG-021b, CHG-021c, CHG-021d, CHG-021e, CHG-FE-007
- **软匹配（module 推断，非 commit 实证）**：CHG-020, CHG-021a, CHG-021b, CHG-021c, CHG-021d, CHG-021e, CHG-022, CHG-023, CHG-024, CHG-025
- 结论：已通过 commit 实证关联到上述代码 Change。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
为什么需要做？
存在什么问题？
业务背景是什么？
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
本需求最终要达到什么效果？
---
## 设计方案
总体设计。
涉及哪些模块。
为什么这样设计。
如果有多种方案，请记录最终选择及原因。
---
## 实现记录
已实证的代码变更：
- `CHG-021a`：见代码仓对应 Change 详细档（`/changes/CHG-021a.md`）
- `CHG-021b`：见代码仓对应 Change 详细档（`/changes/CHG-021b.md`）
- `CHG-021c`：见代码仓对应 Change 详细档（`/changes/CHG-021c.md`）
- `CHG-021d`：见代码仓对应 Change 详细档（`/changes/CHG-021d.md`）
- `CHG-021e`：见代码仓对应 Change 详细档（`/changes/CHG-021e.md`）
- `CHG-FE-007`：见代码仓对应 Change 详细档（`/changes/CHG-FE-007.md`）
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成
- UAT（L6）：结果
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
