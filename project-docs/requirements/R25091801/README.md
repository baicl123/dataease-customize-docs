---
需求编号: R25091801
任务名称: 模板管理鼠标经过取消名称提示
任务状态: 已投产
系统: BI
功能模块: 模板
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/9/18 0:00
开发跟进人: 陈泽林
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-009
---
# 模板管理鼠标经过取消名称提示
## 任务描述
模板管理页面：当鼠标经过模板时，取消模板名称的 tooltip 提示（避免干扰）。
## 背景
模板卡片在 hover 时弹出名称提示，但名称已直接可见，提示冗余且影响体验，需去掉。
## 目标
模板管理列表 hover 模板时不显示名称 tooltip。
## 设计方案
模板管理前端（`pages/panel/main.ts` 模板列表，CHG-FE-009 体系）移除/禁用名称 `tooltip` 或 `show-overflow-tooltip`。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- 模板管理列表组件（CHG-FE-009）hover 名称 tooltip 去除。
## 后端设计
- 无。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与模板列表 tooltip 逻辑核对 → 标注"数据质量待核实"。
- CHG 关联：模板前端 → CHG-FE-009。
## 测试与验收
- 鼠标经过模板卡片，名称不再弹出 tooltip 提示。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/pages/panel/main.ts`（CHG-FE-009）
