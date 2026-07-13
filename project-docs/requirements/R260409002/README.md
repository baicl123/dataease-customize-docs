---
需求编号: R260409002
任务名称: 数据集、若依
任务状态: 已投产
系统: BI,admin
功能模块:
  - 数据集
  - 若依
任务分类: bug
优先级: 3
登记人: 董婉晴
登记日期: 2026/4/9 9:40
开发跟进人: 陈泽林
测试跟进人: -
投产日期: 2026年4月9日
commit-id:
  - 59eb3c5c
关联Change:
  - CHG-014
  - CHG-FE-001
推断Change:
  - CHG-007a
  - CHG-007b
  - CHG-008
  - CHG-009
  - CHG-010
  - CHG-011a
  - CHG-011b
  - CHG-012
  - CHG-013
  - CHG-014
  - CHG-015
  - CHG-016
  - CHG-017
  - CHG-018
  - CHG-019
  - CHG-AUTHCTX
  - CHG-BIPERM-DTO
  - CHG-COPILOT
  - CHG-KRB
  - CHG-LOGIN
  - CHG-ORA
  - CHG-PROXY
  - CHG-RESDESC
  - CHG-RUOYI
  - CHG-SQLERR
  - CHG-SQLLINEAGE
  - CHG-SYSCONF
  - CHG-TEST-DEL
  - CHG-UASS-AD
updated: 2026-07-10
---
# R260409002 - 数据集、若依
## 任务描述
行列权限配置，行权限状态添加过滤为AND时，把条件置空确定，行权限状态一直是已设置
## 来源与元数据
- 腾讯文档：[数据查询系统-事项跟踪](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)（sheet: todo）
- 系统：BI,admin
- 功能模块：数据集、若依
- 任务分类：bug
- 优先级：3（文档优先级列恒为 0，无实际分级，统一置默认 3）
- 登记人：董婉晴 ｜ 登记日期：2026/4/9 9:40
- 投产版本号：- ｜ 投产日期：2026年4月9日
- 开发跟进人：陈泽林（已完成）｜ 测试跟进人：-（-）
- commit-id：59eb3c5c
## 代码关联（交叉核对）
- **硬匹配（commit 实证）**：CHG-014, CHG-FE-001
- **软匹配（module 推断，非 commit 实证）**：CHG-007a, CHG-007b, CHG-008, CHG-009, CHG-010, CHG-011a, CHG-011b, CHG-012, CHG-013, CHG-014, CHG-015, CHG-016, CHG-017, CHG-018, CHG-019, CHG-AUTHCTX, CHG-BIPERM-DTO, CHG-COPILOT, CHG-KRB, CHG-LOGIN, CHG-ORA, CHG-PROXY, CHG-RESDESC, CHG-RUOYI, CHG-SQLERR, CHG-SQLLINEAGE, CHG-SYSCONF, CHG-TEST-DEL, CHG-UASS-AD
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
- `CHG-014`：见代码仓对应 Change 详细档（`/changes/CHG-014.md`）
- `CHG-FE-001`：见代码仓对应 Change 详细档（`/changes/CHG-FE-001.md`）
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：结果
- UAT（L6）：结果
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
