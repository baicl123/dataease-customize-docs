---
需求编号: R260312004
任务名称: 繁体下全选显示 el.selectall 修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 陈泽林
登记日期: 2026/3/13 12:20
开发跟进人: 陈泽林
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - b9c75678
updated: 2026-07-13
关联Change:
  - CHG-FE-008
---
# R260312004 - 繁体下全选显示 el.selectall 修复
## 任务描述
修复繁体（tw）语言下"全选"显示为 `el.selectall`（Element Plus 默认未翻译 key）的问题。
## 背景
Element Plus 繁体语言包 `zh-tw` 的 `el.colorpicker.selectAll` 缺失，导致颜色选择器/相关组件在繁体下展示原始 key `el.selectall`。
## 目标
为繁体语言包补齐 `el.colorpicker.selectAll = '全選'`，使"全选"正确显示。
## 设计方案
构造 `twLocale`（基于 `tw` 深拷贝），覆盖 `el.colorpicker.selectAll = '全選'`，并在 `elLocaleMap` 中以 `tw: twLocale` 注册。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/store/modules/locale.ts`（CHG-FE-008）
- 新增 `const twLocale = { ...tw, el: { ...tw.el, colorpicker: { ...tw.el.colorpicker, selectAll: '全選' } } }`。
- `elLocaleMap` 的 `tw` 由 `tw` 改为 `twLocale`。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show b9c75678`（commit message：修复繁体全选问题，作者 czl，2026-03-13）的真实改动：
- `locale.ts`：构造 `twLocale` 覆盖 `el.colorpicker.selectAll = '全選'`，`elLocaleMap.tw` 使用该覆盖对象。
## 测试与验收
- 繁体语言下：颜色选择器"全选"显示为「全選」，不再显示 `el.selectall`。
- 回归：简体/英文语言显示正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/store/modules/locale.ts`
