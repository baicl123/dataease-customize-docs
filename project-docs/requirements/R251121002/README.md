---
需求编号: R251121002
任务名称: 权限问题：1、数据分析角色无法创建数据集，反而可以创建数据源。2、如果没有权限，不应该显示相关菜单或者功能按钮。
任务状态: 已投产
系统: BI
功能模块: DataEase
任务分类: bug
优先级: 5
登记人: 白春礼
登记日期: 2025/11/21 14:17
开发跟进人: 
测试跟进人: 
commit-id: []
投产日期: 2026/1/22
updated: 2026-07-13
关联Change: []
---
## 任务描述
权限配置问题两类：
1. 数据分析角色本应可创建数据集，实际却无法创建数据集、反而可以创建数据源（角色权限错配）。
2. 用户无权限时，相关菜单或功能按钮仍显示（应隐藏/禁用）。
## 背景
角色-权限映射与实际期望不符，且前端缺少按权限隐藏菜单/按钮的控制，造成越权可见或功能不可用。
## 目标
- 数据分析角色正确获得「创建数据集」权限、移除「创建数据源」权限。
- 无权限的功能菜单/按钮不显示。
## 设计方案
1. 调整角色权限分配（菜单 `perms`/角色菜单关联），使数据分析角色权限符合预期。
2. 前端对所有功能入口加 `vertifyAuth` 权限指令/显隐控制，无权限即隐藏。
## 数据库设计
- 推测修正 `sys_role_menu`/`sys_menu` 的权限标识（`perms`），使数据分析角色菜单权限正确。
- 属权限数据调整，可能含初始化 SQL。
## API设计
数据质量待核实：未见新增接口证据，为权限数据/前端控制调整。
## 前端设计
- 源码线索（已核实）：`core/core-frontend/src/modify/directive/Permission/index.ts`（`vertifyAuth` 指令）、`layout/components/AccountOperator.vue`、`modify/store/userInfo.ts`、`components/data-visualization/DvToolbar.vue`、`modify/views/share/share/ShareGrid.vue` 均参与角色/权限控制。
- 推测前端对创建数据集/数据源按钮、相关菜单加权限指令，按用户角色权限显隐。
## 后端设计
数据质量待核实：后端菜单接口按角色返回可见菜单与权限集合；关键操作（创建数据集/数据源）后端二次校验角色权限。
## 实现记录
- 无 commit id（CSV 未登记），依据 CSV 描述 + 源码线索（Permission 指令、角色控制文件）推断，标注「数据质量待核实」。
- 关联 Change（推断）：CHG-FE-008（前端权限/菜单）/ CHG-RUOYI（角色权限数据）。
- 关联需求：R25061101（角色控制体系）、R25102409/011（授权用户查询）。
## 测试与验收
- 数据分析角色登录：可创建数据集、不可创建数据源。
- 无权限的菜单/按钮对用户不可见（或禁用）。
- 越权操作被后端拦截。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/modify/directive/Permission/index.ts`、`layout/components/AccountOperator.vue`、`modify/store/userInfo.ts`
