---
需求编号: R25061101
任务名称: 角色控制
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/6/11 0:00
开发跟进人: 陈泽林
测试跟进人: 
commit-id: []
投产日期: 2025/10/29
updated: 2026-07-13
关联Change: []
---
## 任务描述
角色权限控制增强：基于角色（如数据分析角色）控制用户可执行的操作与可见菜单/按钮，落实最小权限原则与合规要求。
## 背景
早期角色权限粒度不足，存在「该禁的没禁、该放的没放」问题，需细化角色对功能/菜单/按钮的控制。
## 目标
- 按角色控制功能可用性（如数据分析角色可建数据集不可建数据源）。
- 无权限时不显示相关菜单或按钮。
## 设计方案
沿用若依角色权限体系（`vertifyAuth` 权限指令 + 菜单/按钮 `perms` 标识），对关键功能入口加角色/权限校验，无权限则隐藏或拦截。
## 数据库设计
未识别结构变更（角色-菜单-权限关系沿用 `sys_role`/`sys_menu`/`sys_role_menu` 体系）。
## API设计
数据质量待核实：未见新增接口证据，为前端权限指令/菜单控制，非独立端点。
## 前端设计
- 源码线索（已核实）：`core/core-frontend/src/modify/directive/Permission/index.ts`（权限指令 `vertifyAuth`）、`core/core-frontend/src/layout/components/AccountOperator.vue`、`core/core-frontend/src/modify/store/userInfo.ts`、`core/core-frontend/src/components/data-visualization/DvToolbar.vue`、`core/core-frontend/src/modify/views/share/share/ShareGrid.vue` 均涉及角色/权限控制。
- 推测前端通过 `vertifyAuth('xxx:xxx:xxx')` 指令或 `v-permission` 控制按钮显隐，菜单依据角色权限过滤。
## 后端设计
- 数据质量待核实：后端在 `AccountOperator`/`userInfo` store 加载用户角色与权限集合，菜单接口按角色返回可见菜单；关键操作后端二次校验角色。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（Permission 指令、角色控制文件）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-FE-008（前端权限/菜单）/ CHG-RUOYI（角色权限体系）。
- 关联需求：R251121002（数据分析角色权限细化）为本需求的具体落地场景。
## 测试与验收
- 数据分析角色登录：可创建数据集、不可创建数据源，相关菜单/按钮按角色显隐。
- 越权操作被后端拦截。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/modify/directive/Permission/index.ts`、`layout/components/AccountOperator.vue`、`modify/store/userInfo.ts`
