---
需求编号: R25091505
任务名称: 取消公共/授权/私有数据源分类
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
# R25091505 - 取消公共/授权/私有数据源分类
## 任务描述
来自腾讯文档：取消公共数据源、授权数据源、私有数据源。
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
调整数据源的分类体系，取消“公共数据源 / 授权数据源 / 私有数据源”三类特殊数据源的区分（合并为统一的数据源/文件夹树管理）。
涉及模块：数据源前端树/分类（`datasource/index.vue`）。
接口设计：见 [api.md](api.md)（本需求无新增接口）。
涉及原版文件（基于源码检索推断）：
- `core/core-frontend/src/views/visualized/data/datasource/index.vue`（CHG-FE-006；仍存在 `AUTHORIZED_DATASOURCE_CONFIG` 配置 `authorizedSuperFolders:['授权数据源']` / `publicSuperFolders:['公共数据源']` / `privateSuperFolders:['私有数据源']` 及对应固定 ID `-1002L`/`-1003L`/`-1001L`，约 635–645 行；并配合 `addAuthorizedDataSourceFlag` 递归为树节点打类型标识，约 658 行）
> ⚠️ 待核实：当前源码仍保留上述三类 superFolder 配置与固定 ID，需人工确认“取消”究竟体现在哪一层（如仅收起 UI 入口 / 不再允许新建 / 后端识别逻辑变更）。本 README 以源码现状 + CSV 描述记录，不排除“取消”动作在后续版本已回退或仅前端隐藏。
---
## 数据库设计
无数据库结构变更（三类分类基于固定 ID 的 superFolder 节点识别，非独立表，待核实）。
---
## API设计
见 [api.md](api.md)。
---
## 前端设计
- `datasource/index.vue`：树节点分类与权限标识（`addAuthorizedDataSourceFlag` 递归处理公共/授权/私有 superFolder 及其子节点）；“取消”体现为不再强调三类独立分类入口（具体收口方式待核实）。
---
## 后端设计
无后端逻辑改动（待核实；三类分类以前端 superFolder 固定 ID 识别为主）。
---
## 实现记录
> 无 commit 可核对，以下为源码检索推断（待核实）：
- `datasource/index.vue`：`AUTHORIZED_DATASOURCE_CONFIG` 与 `addAuthorizedDataSourceFlag`（CHG-FE-006）。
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
