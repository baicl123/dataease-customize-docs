---
需求编号: R251126002
任务名称: 看板按钮在菜单表中控制显示
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: 合规性与审计
优先级: 5
登记人: 罗春
登记日期: 2025/11/26 11:11
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
投产日期: 2026年1月8日
commit-id:
  - 03c6c002c
updated: 2026-07-13
关联Change:
  - CHG-FE-004
  - CHG-SHARE-PANEL
---
# R251126002 - 看板按钮在菜单表中控制显示
## 任务描述
将 DataEase 的所有功能性菜单和按钮全部加入到菜单表中，改代码前请先更新腾讯文档中的菜单分析思维导图导入。看板（仪表板/数据大屏）的更多操作按钮需按菜单权限（`boardMove`/`boardRename`/`boardDelete`/`boardNewEmpty`/`boardNewTemplate`）在菜单表中受控显示。
## 背景
原"更多操作"菜单（`DvHandleMore` / `DeResourceTree` 的 `menuList`）未与菜单权限表（`sys_menu`）挂钩，导致即便用户在菜单表中禁用了相关按钮，前端仍显示。需让这些按钮的 `perm` 与菜单表权限码一致，由 `vertifyAuth` 过滤。
## 目标
看板的移动/重命名/删除/空白新建/模板新建按钮受菜单权限控制，菜单表中禁用即隐藏。
## 设计方案
- `DeResourceTree.vue` 的 `menuList` / `resourceTypeList` / `menuListWithCopy` 各菜单项补充 `perm` 字段（`boardMove`/`boardRename`/`boardDelete`/`boardNewEmpty`/`boardNewTemplate`）。
- `DvHandleMore.vue` 增加 `menuAuth` prop，`menus` 构建时对每项 `!item.perm || vertifyAuth(item.perm)` 过滤；并透传 `:menu-auth` 给 `ShareHandler`。
## 数据库设计
无数据库结构变更（按钮权限码对应既有的 `sys_menu` 记录）。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
- `core/core-frontend/src/views/common/DeResourceTree.vue`（CHG-FE-004）：`move`/`rename`/`delete`/`newLeaf`/`newFromTemplate` 菜单项增加 `perm` 字段；后续 `menuListWithCopy` 同类补充。
- `core/core-frontend/src/components/handle-more/src/DvHandleMore.vue`（CHG-SHARE-PANEL）：新增 `menuAuth` prop（默认 `true`）；`menus` 由 `menuList.map` 改为 `menuList.filter(item => !item.perm || vertifyAuth(item.perm)).map(...)`；`<ShareHandler>` 透传 `:menu-auth`。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show 03c6c002c`（commit message：`看板按钮在菜单表中控制显示`，作者 lxj，2025-12-17）的真实改动：
- `DeResourceTree.vue`：多处菜单项定义追加 `perm`，例如 `command: 'move', perm: 'boardMove'`、`'rename', perm: 'boardRename'`、`'delete', perm: 'boardDelete'`、`'newLeaf', perm: 'boardNewEmpty'`、`'newFromTemplate', perm: 'boardNewTemplate'`。
- `DvHandleMore.vue`：引入 `vertifyAuth`，`menus` 通过 `vertifyAuth(item.perm)` 过滤无权限项；新增 `menuAuth` prop 与透传。
## 测试与验收
- 菜单表中禁用 `boardMove` 等权限码：对应看板操作按钮不再显示。
- 有权限时：按钮恢复正常。
- 回归：仪表板/数据大屏更多操作（复制/移动/重命名/删除/新建）交互不受影响。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/common/DeResourceTree.vue`
