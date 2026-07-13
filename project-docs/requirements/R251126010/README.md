---
需求编号: R251126010
任务名称: 新建数据源类型按钮纳入菜单表权限控制
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/11/26 11:11
开发跟进人: 刘兴娟
测试跟进人: 罗春
commit-id:
  - b624ebd6
投产日期: 2026年1月22日
updated: 2026-07-10
关联Change:
  - CHG-FE-006
---
# R251126010 - 新建数据源类型按钮纳入菜单表权限控制
## 任务描述
（分支类型：feat 新功能）数据分析角色只可以上传 Excel，不可以新建别的数据源。将新建数据源里选择类型的按钮加入到菜单表中，从角色层面做此设置。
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
新建数据源的"类型选择"列表按菜单表权限（perm）过滤：不同数据源分类（OLTP/OLAP/DL/OTHER/LOCAL）对应不同的 perm 键，前端按 `vertifyAuth` 仅展示当前角色有权限的数据源类型，实现"数据分析角色只能上传 Excel（LOCAL/file）"的约束。
涉及模块：
- 前端：`DsTypeList.vue`（类型选择列表）、`datasource/form/index.vue`（数据源表单）
- 权限指令：`vertifyAuth`
涉及原版文件：`core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`、`core/core-frontend/src/views/visualized/data/datasource/form/index.vue`
---
## 数据库设计
无数据库结构变更。
---
## API设计
无新增/修改后端 API。权限控制在前端类型列表过滤层面完成。
。
---
## 前端设计
- `DsTypeList.vue`：重构 `currentTypeList` computed：
  - `latestUse` 分支：原逻辑在每个 type 内单独做 `vertifyAuth` 后收集 catalog，存在无权限分类被加入的漏洞；改为先统一遍历 `dsTypes`，按 catalog（OLTP/OLAP/DL/OTHER/LOCAL）做 `vertifyAuth` 过滤，仅收集有权限的 catalog。
  - 指定 `currentType` 分支：增加 `default: hasAuth = false` 兜底与 `index === -1` 返回空，避免越界与无权限类型泄漏。
  - `all` 分支保持按 `vertifyAuth` 过滤后返回。
- `datasource/form/index.vue`：`currentTypeList` 由原先基于全量 `typeList` 映射，改为基于已含权限过滤的 `datasourceTree` 映射，并 `filter(Boolean)` 过滤掉无权限类型。
---
## 后端设计
无后端逻辑变更。
---
## 实现记录
commit `b624ebd6`（"修复创建数据源分类没有在菜单表中控制住"）：
- `core/core-frontend/src/views/visualized/data/datasource/form/DsTypeList.vue`：
  - `currentTypeList` computed 重构：统一按 catalog 做 `vertifyAuth` 过滤，新增 `default` 与越界兜底。
- `core/core-frontend/src/views/visualized/data/datasource/form/index.vue`：
  - `currentTypeList` 改为基于 `datasourceTree`（已权限过滤）映射并过滤无权限类型。
源码核实：当前 `DsTypeList.vue` / `datasource/form/index.vue` 已包含上述按 perm 过滤逻辑；数据源类型权限键（datasourceOLTP/datasourceOLAP/dataLake/dataApi/datasourceFile）与菜单表对齐。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20251226）
- UAT（L6）：结果
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
