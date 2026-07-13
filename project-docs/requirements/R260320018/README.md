---
需求编号: R260320018
任务名称: 新增字体设置（按权限开放系统设置）
任务状态: 已投产
系统: BI
功能模块: 工作台
任务分类: 功能拓展与增强
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/26 16:25
开发跟进人: 陈泽林
commit-id:
  - 49a21a18
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-010
---
# 新增字体设置（按权限开放系统设置）
## 任务描述
新增字体设置能力；系统设置入口由原来的"硬编码 admin（uid=1）"改为按权限（`system:biconfig:list`）开放。
## 背景
系统设置（含字体导入）原仅对 `uid===1` 硬编码管理员可见，无法适配"角色管理员"模型。需改为基于功能权限 `system:biconfig:list` 控制可见性，并新增字体设置入口与字体目录。
## 目标
- 系统设置入口按 `system:biconfig:list` 权限展示（取代 uid===1 硬编码）。
- 新增字体设置能力：菜单 `bi系统设置`（menu_id=2074，perms=`system:biconfig:list`），字体存储目录 `/opt/dataease2.0/data/font`。
## 设计方案
- `AccountOperator.vue`（commit `49a21a18`，CHG-FE-010）：引入 `vertifyAuth`，将系统设置入口由 `if (uid.value === '1')` 改为 `if (vertifyAuth('system:biconfig:list'))`；`linkList` 初始化为空并据权限动态加载。
- 菜单：新增 `sys_menu(2074,'bi系统设置',perms='system:biconfig:list')` 与 `sys_role_menu(1,2074)`。
- 运维：创建字体目录 `/opt/dataease2.0/data/font`。
## 数据库设计
无业务 DDL；涉及菜单种子数据：
```sql
INSERT INTO sys_role_menu (role_id, menu_id) VALUES(1, 2074);
INSERT INTO sys_menu (menu_id, menu_name, parent_id, order_num, path, component, query, route_name, is_frame, is_cache, menu_type, visible, status, perms, icon, create_by, create_time, update_by, update_time, in_layout, auth, remark)
VALUES (2074, 'bi系统设置', 2000, 9, '', NULL, NULL, '', 1, 0, 'F', '0', '0', 'system:biconfig:list', '#', 'HDSsys', NULL, '', '', NULL, NULL, 'codrpt');
```
## API设计
无新增或变更接口（菜单为种子数据，目录为运维操作）。
## 前端设计
- `core/core-frontend/src/layout/components/AccountOperator.vue`（约 27–115 行，commit `49a21a18`）：`linkList` 初值改 `[]`，系统设置入口 `vertifyAuth('system:biconfig:list')` 控制（CHG-FE-010）。
## 后端设计
- 权限 `system:biconfig:list` 经若依权限体系校验（CHG-FE-010 关联若依/permission）。
## 实现记录
- commit `49a21a18`（开启导入字体）：`AccountOperator.vue` +13/-9（引入 vertifyAuth、linkList 初值改空、uid===1 改为 vertifyAuth 权限判断，原分支注释保留）。
## 测试与验收
- 具备 `system:biconfig:list` 权限的用户，头像菜单可见"系统设置/BI系统设置"入口并可进入字体设置；无权限用户不可见。
- 字体目录 `/opt/dataease2.0/data/font` 存在，字体导入可用。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/layout/components/AccountOperator.vue`（CHG-FE-010）
- 种子 SQL：sys_menu(2074)/sys_role_menu(1,2074)
