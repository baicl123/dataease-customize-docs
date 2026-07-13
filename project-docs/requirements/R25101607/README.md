---
需求编号: R25101607
任务名称: 数据集权限更新/新增日志标题为空修正
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 日志优化
优先级: 3
登记人: 董婉晴
登记日期: 2025-10-16
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 316c26d3
投产日期: 2025-10-29
updated: 2026-07-10
关联Change:
  - CHG-009
---
# R25101607 - 数据集权限更新/新增日志标题为空修正
## 任务描述
数据集下更新权限或者新增权限日志 title 列为空。
> 来源：腾讯文档《数据查询系统-事项跟踪》sheet=todo，需求ID R25101607；登记人 董婉晴，登记日期 2025-10-16，投产日期 2025-10-29。
- 腾讯文档行：[链接](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 优先级说明：优先级 3（一般）。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集权限更新/新增时，操作日志 title 列空白，无法在审计日志中识别具体操作。）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充：数据集权限变更的操作日志 title 应正确显示为"数据集"。）
---
## 设计方案
总体设计：修正 `SysAuthShareController.updateAuthShare` 上的 `@Log` 注解 `title` 取值。原注解使用 SpEL 表达式 `title = "#sysAuthShare.resourceType"`，运行期 `resourceType` 取不到值（为空），导致操作日志 title 列为空。改为字面量 `title = "数据集"` 后，日志标题稳定显示为"数据集"。
涉及模块：权限分享模块（`modify/controller/SysAuthShareController`）。
为什么这样设计：`@Log` 由 AOP 切面将 `title` 写入操作日志表；SpEL 取参为空即落空字符串。使用字面量可彻底规避取值失败，确保日志标题恒为"数据集"。
- 接口设计：无新增或变更接口。
- 涉及原版文件：`SysAuthShareController.java`（Controller 层，声明式注解）
---
## 数据库设计
无表结构变更。操作日志写入既有系统操作日志表（由 `@Log` 切面落库）。本次仅修正 `updateAuthShare` 调用时写入的 `title`（"数据集"），不改变表结构。
---
## API设计
- `GET /updateAuthShare`（`SysAuthShareController.updateAuthShare(SysAuthShare)`）：数据集权限分享/更新接口。修正 `@Log` 后，调用该接口时操作日志 title 记为「数据集」、description 记为「更新权限」。
> 说明：该接口同时承担"新增/更新"权限分享，故日志 description 统一为"更新权限"。
。 。
---
## 前端设计
页面变化：无前端代码改动。本需求为纯后端 `@Log` 注解修正。
权限控制：无变更。
---
## 后端设计
修改：
- `SysAuthShareController.updateAuthShare`：`@Log` 的 `title` 由 `#sysAuthShare.resourceType`（运行期为空）改为字面量 `"数据集"`；`description` 为 `"更新权限"`，`businessType` 经后续精修为 `GRANT`（授权）。
权限校验：无新增；`updateAuthShare` 既有鉴权保留。
事件：无新增。
---
## 实现记录
commit `316c26d3`（Author: liuxingjuan，日期 2025-10-16，说明「仪表板数据集日志信息优化」）**已验证存在于代码仓**。
本需求相关 hunk：
- `core/core-backend/src/main/java/io/dataease/modify/controller/SysAuthShareController.java`：
  - 修改前：`@Log(title = "#sysAuthShare.resourceType", description = "更新权限", businessType = BusinessType.UPDATE, excludeParamNames = {"pageNum","pageSize","isPerm"})`
  - 修改后：`@Log(title = "数据集", description = "更新权限", businessType = BusinessType.UPDATE, excludeParamNames = {"pageNum","pageSize","isPerm"})`
  - 根因：`#sysAuthShare.resourceType` 为 SpEL 表达式，运行期取空，导致日志 title 列为空；改为字面量"数据集"修复。
源码核实（3.4）：当前 `dev-vs-v2.10.7` 分支代码确为 `@Log(title = "数据集", description = "更新权限", businessType = BusinessType.GRANT, excludeParamNames = {"pageNum","pageSize","isPerm"})`——`title="数据集"` 修复已落地并稳定；`businessType` 后续由 `UPDATE` 精修为 `GRANT`（授权语义更准确），属该接口的后续小修，不影响本需求修复点。
关联变更（已投产）：
- CHG-009（`sys-user-role-menu` · BI 资源分享 ACL，含 `SysAuthShareController.java`）：`updateAuthShare` 的 @Log 修正落在此 Change → **硬匹配**（commit 实证 + hunk 比对）。
- 同 commit 的 `SysAuthDrShareController`(CHG-010，description 微调)、`DatasourceServer`(CHG-021d，创建文件夹日志)、`DataVisualizationServer`(CHG-026，仪表板/大屏重命名/移动日志) 分别对应其它日志问题，不列入本需求关联。
---
## 测试与验收
- 单元测试：（待补充）
- SIT（L2）：（待补充；测试跟进人 董婉晴）
- UAT（L6）：（待补充）
---
## Review 记录
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
