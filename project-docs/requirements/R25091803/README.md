---
需求编号: R25091803
任务名称: 工具箱/模板管理去除 DataEase 图标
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
  - CHG-FE-010
---
# 工具箱/模板管理去除 DataEase 图标
## 任务描述
工具箱 / 模板管理中的 DataEase 图标需要去掉（统一为自有品牌/无 logo 展示）。
## 背景
工具箱与模板管理界面展示 DataEase 原生图标，与定制化品牌不一致，需去除。
## 目标
工具箱与模板管理界面不再展示 DataEase 图标。
## 设计方案
前端在工具箱、模板管理相关组件移除 DataEase 图标引用（`pages/panel/main.ts` 模板管理 CHG-FE-009；工具箱入口 CHG-FE-010 体系）。
## 数据库设计
无。
## API设计
无新增或变更接口。
## 前端设计
- 模板管理（`pages/panel/main.ts`，CHG-FE-009）与工具箱入口（CHG-FE-010）去除 DataEase 图标。
## 后端设计
- 无。
## 实现记录
- 无 commit 可 `git show`（CSV 未记录）。据 CSV 描述与模板/工具箱前端图标逻辑核对 → 标注"数据质量待核实"。
- CHG 关联：模板前端 → CHG-FE-009；工具箱入口 → CHG-FE-010。
## 测试与验收
- 工具箱与模板管理界面不再显示 DataEase 图标。
## Review记录
（无）
## 参考资料
- 前端：`core/core-frontend/src/pages/panel/main.ts`（CHG-FE-009）
