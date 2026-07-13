---
需求编号: R260320027
任务名称: 系统设置入口指向修正（避免打开空页面）
任务状态: 已投产
系统: BI
功能模块: 工作台
任务分类: 业务需求变更
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/30 17:44
开发跟进人: 陈泽林
commit-id:
  - c2a7e144
投产日期: 2026年4月9日
updated: 2026-07-13
关联Change:
  - CHG-FE-010
---
# 系统设置入口指向修正（避免打开空页面）
## 任务描述
系统设置入口打开后指向空页面，需要点击左侧菜单才能看到内容（入口路由不准确）。
## 背景
`AccountOperator.vue` 中系统设置链接原指向 `/sys-setting/parameter`（具体子页），但该子路由在未先进入父布局时渲染为空。需将入口改为父级 `/sys-setting`，由左侧菜单正常展开内容。
## 目标
点击系统设置入口直接进入 `/sys-setting` 父页面，正常展示设置内容，不再出现空页面。
## 设计方案
`AccountOperator.vue`（commit `c2a7e144`，CHG-FE-010）将系统设置链接由 `/sys-setting/parameter` 改为 `/sys-setting`。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/layout/components/AccountOperator.vue`（约 101–104 行，commit `c2a7e144`）：`linkLoaded([{ id: 4, link: '/sys-setting', ... }])`（原为 `/sys-setting/parameter`）（CHG-FE-010）。
## 后端设计
- 无。
## 实现记录
- commit `c2a7e144`（设置系统参数打开为空，需点击左侧菜单）：`AccountOperator.vue` +1/-1（链接 `/sys-setting/parameter` → `/sys-setting`）。
## 测试与验收
- 点击头像菜单"系统设置"，直接进入 `/sys-setting` 正常展示设置内容，不再为空页面。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/layout/components/AccountOperator.vue`（CHG-FE-010）
