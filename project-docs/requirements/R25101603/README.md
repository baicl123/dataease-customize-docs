---
需求编号: R25101603
任务名称: 移动成功提示信息修改
任务状态: 已投产
系统: BI
功能模块:
  - 仪表板
任务分类: bug
优先级: 3
登记人: 罗春
登记日期: 2025-10-16
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - eac18026
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-FE-004
---
# R25101603 - 移动成功提示信息修改
## 任务描述
移动操作成功，显示的是保存成功。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101603；登记人 罗春，登记日期 2025-10-16，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：资源移动成功后提示文案错误显示为"保存成功"，应区分移动/保存。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：移动操作成功时提示"移动成功"，保存时提示"保存成功"。）
---
## 设计方案
总体设计：前端提示文案按操作类型区分。commit `eac18026`（「仪表板移动成功提示信息更改为移动成功」）在 `DeResourceGroupOpt.vue` 的 `saveResource` 中，将统一的 `ElMessage.success(t('visualization.save_success'))` 改为按 `cmd.value` 判断：`move` 时显示 `t('data_set.moved_successfully')`（移动成功），其余显示 `t('visualization.save_success')`（保存成功）。
涉及模块：资源树/分组操作前端（`frontend-views`，`DeResourceGroupOpt.vue`）。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`DeResourceGroupOpt.vue`
---
## 数据库设计
无数据库修改（纯前端文案）。
---
## API设计
无后端接口变更（仅调整 `ElMessage.success` 文案）。。 。
---
## 前端设计
页面变化：资源移动成功提示由"保存成功"改为"移动成功"。
- `DeResourceGroupOpt.vue` `saveResource`：
  ```ts
  ElMessage.success(cmd.value === 'move' ? t('data_set.moved_successfully') : t('visualization.save_success'))
  ```
权限控制：无变更。
---
## 后端设计
无后端代码改动。
---
## 实现记录
commit `eac18026`（Author: liuxingjuan，日期 2025-10-16，说明「仪表板移动成功提示信息更改为移动成功」）**已验证存在于代码仓**。
改动文件（1 个，+1/-1）：
- `core/core-frontend/src/views/common/DeResourceGroupOpt.vue`：`saveResource` 中成功提示按 `cmd` 区分移动/保存。
关联变更（已投产）：
- `DeResourceGroupOpt.vue` → **CHG-FE-004**（frontend-views · 资源树/工具栏/工作台授权门控）→ 硬匹配（commit 实证）。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 罗春）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
