---
需求编号: R25092508
任务名称: 删除和更新权限时校验管理员数量
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 功能拓展与增强
优先级: 5
登记人: 罗春
登记日期: 2025/9/25 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
  - CHG-010
---
# R25092508 - 删除和更新权限时校验管理员数量
## 任务描述
来自腾讯文档：删除和更新权限时判断管理员数量，保证至少得有一个拥有管理权限的人。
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
删除/更新数据源授权时，需保证资源至少保留一个管理员，避免“删光管理员导致无人可管理”的非法状态。
- **后端**：`SysAuthDrShareServiceImpl.checkAdminCountBeforeDelete`（约 232 行）在删除授权前查询当前管理员数量（`countAdminsByResourceId`），统计待删除的管理员数（`authDetails === 1` 计为管理员），若 `currentAdminCount - adminToDeleteCount <= 0` 则抛出 `RuntimeException("不能删除所有管理员，至少需要保留一个管理员")`（约 282 行）。更新路径亦存在相应校验（`checkAdminCountBeforeUpdate` 相关逻辑，约 776 行附近）。
- **前端**：`authDrShare.vue` 中管理员行（`authDetails === 1`）的权限下拉与删除按钮在 `adminCount === 1` 时禁用（约 73、117 行，`adminCount` 约 2563 行），`adminCount` 统计当前管理员数量，防止界面上误删最后一个管理员。
涉及模块：数据源授权对话框（前端）、数据源授权服务（后端）。
接口设计：见 [api.md](api.md)。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；`adminCount` 约 2563 行、管理员行禁用保护约 73/117 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；`checkAdminCountBeforeDelete` 约 232 行、删除校验约 282 行、更新校验约 776 行）
---
## 数据库设计
无数据库结构变更（待核实）；校验依赖 `sys_auth_dr_share` 表中 `auth_details = 1`（管理员）的记录计数。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：管理员行（`authDetails === 1`）在 `adminCount === 1` 时禁用权限下拉与删除按钮，前端拦截最后一个管理员被移除。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：删除前 `checkAdminCountBeforeDelete` 校验管理员数量，不足则抛异常；更新路径对应校验，保证资源至少保留一个管理员。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：管理员数量保护（CHG-FE-001）。
- `SysAuthDrShareServiceImpl.java`：删除/更新前管理员数量校验（CHG-010）。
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
