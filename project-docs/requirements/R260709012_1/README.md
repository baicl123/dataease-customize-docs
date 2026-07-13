---
需求编号: R260709012_1
任务名称: 仪表板/数据大屏/数据集一键设置行列权限
任务状态: 计划中
系统: BI
功能模块:
  - 仪表板
  - 数据大屏
  - 数据源
  - 数据集
  - 若依
任务分类: 功能拓展与增强
优先级: 3
登记人: 罗春
登记日期: 2026/7/9 15:34
开发跟进人: -
测试跟进人: -
投产日期: 
commit-id: []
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
  - CHG-026
  - CHG-027
  - CHG-AUTHCTX
  - CHG-BIPERM-DTO
  - CHG-COPILOT
  - CHG-FE-005
  - CHG-FE-006
  - CHG-FE-007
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
# R260709012_1 - 仪表板/数据大屏/数据集一键设置行列权限
## 任务描述
对数据集、仪表板、数据大屏提供「一键设置行列权限」入口。仪表板、数据大屏的行权限设置与数据集的行权限设置同步。新建时选择行权限控制字段（部门名称或部门 id）和行权限模式（按单位授权）；后续添加授权对象默认按该模式控制权限，也支持单独对个别授权对象修改模式（如改为可查看全部行数据）；管理员默认拥有全部行权限。
## 来源与元数据
- 腾讯文档：[数据查询系统-事项跟踪](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)（sheet: todo）
- 系统：BI
- 功能模块：仪表板、数据大屏、数据源、数据集、若依
- 任务分类：功能拓展与增强
- 优先级：3（文档优先级列恒为 0，无实际分级，统一置默认 3）
- 登记人：罗春 ｜ 登记日期：2026/7/9 15:34
- 投产版本号：- ｜ 投产日期：-
- 开发跟进人：-（-）｜ 测试跟进人：-（-）
- commit-id：（文档未记录）
## 代码关联（交叉核对）
- 硬匹配（commit 实证）：无（文档未记录 commit 或 commit 在代码仓中未找到）
- **软匹配（module 推断，非 commit 实证）**：CHG-007a, CHG-007b, CHG-008, CHG-009, CHG-010, CHG-011a, CHG-011b, CHG-012, CHG-013, CHG-014, CHG-015, CHG-016, CHG-017, CHG-018, CHG-019, CHG-020, CHG-021a, CHG-021b, CHG-021c, CHG-021d, CHG-021e, CHG-022, CHG-023, CHG-024, CHG-025, CHG-026, CHG-027, CHG-AUTHCTX, CHG-BIPERM-DTO, CHG-COPILOT, CHG-FE-005, CHG-FE-006, CHG-FE-007, CHG-KRB, CHG-LOGIN, CHG-ORA, CHG-PROXY, CHG-RESDESC, CHG-RUOYI, CHG-SQLERR, CHG-SQLLINEAGE, CHG-SYSCONF, CHG-TEST-DEL, CHG-UASS-AD
- 结论：未记录 commit，但按功能模块可推断关联到上述代码 Change（需人工确认）。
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
涉及文件与 commit 待补充（参见上方代码关联）。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：结果
- UAT（L6）：结果
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
