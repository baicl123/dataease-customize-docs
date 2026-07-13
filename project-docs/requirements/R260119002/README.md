---
需求编号: R260119002
任务名称: 数据大屏删除提示改为"仪表板/数据大屏"
任务状态: 已投产
系统: BI
功能模块: 数据大屏
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/1/19 16:00
开发跟进人: 董婉晴
commit-id:
  - e7ece57e
投产日期: 2026年1月22日
updated: 2026-07-13
关联Change:
  - CHG-FE-011
---
# 数据大屏删除提示改为"仪表板/数据大屏"
## 任务描述
删除数据大屏时，确认弹窗提示的是"删除该仪表板"（文案错误），应改为同时涵盖数据大屏。
## 背景
删除确认文案 `this_dashboard` 原为"确定删除该仪表板吗？"，对数据大屏场景文案不准，造成误导。需在国际化文案中同时覆盖"仪表板/数据大屏"。
## 目标
删除数据大屏时，提示文案准确显示为"确定删除该仪表板/数据大屏吗"。
## 设计方案
修改 `dashboard.this_dashboard` 国际化文案（zh-CN/tw/en 三语），由"仪表板"扩展为"仪表板/数据大屏"；该文案被 `DeResourceTree.vue` 删除确认弹窗复用（仪表板与数据大屏共用 `dashboard` 命名空间）。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- `core/core-frontend/src/locales/zh-CN.ts`（约 359–362 行，commit `e7ece57e`）：`this_dashboard:'确定删除该仪表板吗？'` → `'确定删除该仪表板/数据大屏吗'`。
- `core/core-frontend/src/locales/tw.ts`、`en.ts` 同步修改（CHG-FE-011 国际化）。
## 后端设计
- 无（纯前端文案）。
## 实现记录
- commit `e7ece57e`（删除数据大屏提示修改）：`locales/en.ts`/`tw.ts`/`zh-CN.ts` 各 +1/-1，共 3 文件。
## 测试与验收
- 删除一个数据大屏，确认弹窗提示为"确定删除该仪表板/数据大屏吗"（中文）；切换繁体/英文文案亦正确。
## Review记录
（无）
## 参考资料
- 源码：`core/core-frontend/src/locales/zh-CN.ts`、`tw.ts`、`en.ts`
- 调用方：`core/core-frontend/src/views/common/DeResourceTree.vue`（删除确认弹窗）
