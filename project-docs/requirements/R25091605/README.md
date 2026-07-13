---
需求编号: R25091605
任务名称: 子目录授权页面展示上级目录所拥有人选
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2025/9/16 0:00
开发跟进人: 陈泽林
测试跟进人: 罗春
投产日期: 2025年10月29日
commit-id: []
updated: 2026-07-10
关联Change:
  - CHG-FE-001
  - CHG-010
---
# R25091605 - 子目录授权页面展示上级目录所拥有人选
## 任务描述
来自腾讯文档：子目录授权页面为上级目录所拥有的人选。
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
对子目录（子级数据源/文件夹）进行授权时，授权弹窗的候选范围（用户/部门/岗位/角色）以“上级目录（顶层文件夹）所拥有的人选”为基准：通过 `topLevelResourceId`（约 2602 行）将当前资源锚定到其顶层文件夹，授权范围与上级目录保持一致，避免子目录授权出现上级未拥有的无关人选。
涉及模块：授权前端（`authDrShare.vue`）、授权后端（`SysAuthDrShareServiceImpl`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/components/modify/authDrShare.vue`（CHG-FE-001；`topLevelResourceId` 属性约 2602 行、`dataResourceId` 约 2600 行、候选列表 `listAllUser` 等约 1234 行）
- `core/core-backend/src/main/java/io/dataease/modify/service/impl/SysAuthDrShareServiceImpl.java`（CHG-010；按 `topLevelResourceId`/`dataResourceId` 查询授权范围 `selectAllPermList` 等）
---
## 数据库设计
无数据库结构变更（待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `authDrShare.vue`：依据 `topLevelResourceId`（上级目录）确定授权候选范围，使子目录授权页面展示上级目录所拥有的人选。
---
## 后端设计
- `SysAuthDrShareServiceImpl`：授权查询以顶层文件夹（`topLevelResourceId`）为范围基准，保证子目录授权继承上级目录的人选范围。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `authDrShare.vue`：`topLevelResourceId` 授权范围（CHG-FE-001）。
- `SysAuthDrShareServiceImpl.java`：按顶层目录查询授权范围（CHG-010）。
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
