---
需求编号: R260228001
任务名称: 门户菜单域名配置
任务状态: 已投产
系统: BI
功能模块: 门户
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2026/2/28 10:40
开发跟进人: 刘兴娟
commit-id: []
投产日期: 2026年3月19日
updated: 2026-07-13
关联Change:
  - CHG-FE-010
---
# 门户菜单域名配置
## 任务描述
配置门户相关菜单指向统一域名（`dip.ncb`）下的各前端入口。
## 背景
门户各模块（查询、选择、搜索、分析数据集、工作台、面板、管理）需统一通过 `dip.ncb` 域名访问，菜单 `path` 需更新为对应前端路由。
## 目标
更新 `sys_menu` 中门户菜单（menu_id 3002–3008）的 `path` 指向 `dip.ncb` 各子应用。
## 设计方案
通过 `sys_menu` 数据更新将门户菜单 path 指向：
- 3002 → `http://dip.ncb/query/#/query/index`
- 3003 → `http://dip.ncb/query/#/choose/index`
- 3004 → `http://dip.ncb/query/#/search/index`
- 3005 → `http://dip.ncb/analytics/#/data/dataset`
- 3006 → `http://dip.ncb/analytics/#/workbranch/index`
- 3007 → `http://dip.ncb/analytics/#/panel/index`
- 3008 → `http://dip.ncb/admin/`
## 数据库设计
种子/运维 SQL（更新 `sys_menu.path`）：
```sql
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/query/#/query/index' WHERE `menu_id` = 3002;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/query/#/choose/index' WHERE `menu_id` = 3003;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/query/#/search/index' WHERE `menu_id` = 3004;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/analytics/#/data/dataset' WHERE `menu_id` = 3005;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/analytics/#/workbranch/index' WHERE `menu_id` = 3006;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/analytics/#/panel/index' WHERE `menu_id` = 3007;
UPDATE `sys_menu` SET `path` = 'http://dip.ncb/admin/' WHERE `menu_id` = 3008;
```
## API设计
无新增或变更接口（菜单为种子数据）。
## 前端设计
- 门户菜单经若依菜单配置驱动（CHG-FE-010 体系）。
## 后端设计
- 无（仅菜单数据）。
## 实现记录
- 无 commit 可 `git show`（CSV 仅记录 SQL）。据 CSV 备注 SQL 与门户菜单体系核对 → 标注"数据质量待核实"。
- CHG 关联：前端菜单 → CHG-FE-010。
## 测试与验收
- 各门户菜单点击后跳转至 `dip.ncb` 对应子应用正确页面。
## Review记录
（无）
## 参考资料
- 运维 SQL：`sys_menu` path 更新（menu_id 3002–3008）
