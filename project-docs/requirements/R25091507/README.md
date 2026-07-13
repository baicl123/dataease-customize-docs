---
需求编号: R25091507
任务名称: 子级目录权限标识继承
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
  - CHG-FE-006
---
# R25091507 - 子级目录权限标识继承
## 任务描述
来自腾讯文档：子级目录没有权限（子级目录/数据源需正确继承上级公共/授权/私有数据源的权限标识）。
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
修复数据源树中子级目录/数据源无法正确获得“公共/授权/私有”权限标识的问题：通过递归函数 `addAuthorizedDataSourceFlag` 在构建树时对节点打类型标识，并向下递归到 `node.children`，使子级目录继承上级 superFolder 的类型标识（从而具备对应权限判定）。
涉及模块：数据源前端树（`datasource/index.vue`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；`addAuthorizedDataSourceFlag(nodes, parentTypeFlag)` 约 658 行，对 `node.children` 递归调用（约 692–693 行），将 `parentTypeFlag` 下传给子节点；在树加载/刷新处调用（约 731/734/741 行））
---
## 数据库设计
无数据库结构变更（待核实；权限基于既有授权表与 superFolder 固定 ID 识别）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：`addAuthorizedDataSourceFlag` 递归为树节点（含子级目录）打“公共/授权/私有”类型标识，子节点继承父级标识，确保子级目录具备对应权限判定。
---
## 后端设计
无后端改动（待核实，纯前端树标识递归；实际权限判定仍由 `SysAuthDrShare` 体系支撑，见 R25250805 相关 CHG-010）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：`addAuthorizedDataSourceFlag` 递归子节点打标识（CHG-FE-006）。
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
