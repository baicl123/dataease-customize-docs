---
需求编号: R25091510
任务名称: 移除数据源管理员特殊权限
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/15 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-010
  - CHG-FE-001
---
# R25091510 - 移除数据源管理员特殊权限
## 任务描述
来自腾讯文档：移除数据源管理员特殊权限。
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
取消“管理员”在数据源授权中的隐式特殊权限（如默认拥有全部权限/豁免某些约束），使管理员同样需经显式授权；保留“最后一位管理员不可被降级或删除”的安全保护（`authDetails===1 && adminCount===1` 时禁用编辑/删除，约 73/117 行）。
涉及模块：授权前端（`authDrShare.vue`）、授权后端（`SysAuthDrShareServiceImpl`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；`adminCount` 计算约 2972–2973 行、`authDetails===1 && adminCount===1` 禁用保护约 73/117 行、管理员模板约 163 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`checkAdminCountBeforeUpdate`/`checkAdminCountBeforeDelete` 防管理员归零）
---
## 数据库设计
无数据库结构变更（待核实；权限位 `authDetails` 语义不变）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：移除管理员隐式特殊权限的 UI 表现；保留最后管理员保护（`adminCount===1` 时禁用降级/删除）。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：管理员不再拥有特殊豁免；`checkAdminCountBeforeUpdate`/`checkAdminCountBeforeDelete` 仅保护“管理员数量不为 0”。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：管理员特殊权限移除 + 最后管理员保护（CHG-FE-001）。
- `SysAuthDrShareServiceImpl.java`：管理员保护逻辑（CHG-010）。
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
