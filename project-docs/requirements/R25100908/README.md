---
需求编号: R25100908
任务名称: include/exclude规则弹窗卡顿优化
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: 页面优化
优先级: 5
登记人: 罗春
登记日期: 2025/10/9
开发跟进人: 陈泽林
测试跟进人: 罗春
commit-id: []
投产日期: 2025年10月29日
updated: 2026-07-13
关联Change:
  - CHG-FE-001
---
## 任务描述
点击 include 和 exclude 规则到出现弹窗中间间隔约一秒，有点卡顿，需要优化交互响应。
## 背景
数据源授权对话框中，include/exclude 表匹配规则支持"弹窗编辑"。早期实现在打开规则弹窗时同步加载/渲染数据，存在约 1 秒的延迟，体感卡顿。
## 目标
缩短从点击规则到弹窗呈现的等待时间，消除明显卡顿。
## 设计方案
- 将规则弹窗的打开与数据加载解耦：先展示弹窗骨架，异步加载规则内容（`nextTick` 后再填充），避免主线程阻塞。
- 复用已加载的表清单，减少重复请求。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/components/modify/authDrShare.vue`
- 规则说明与编辑区（约 525-565 行）：`el-alert` 展示规则说明（Schema 下生效、正则、英文逗号"或"、Excel 不区分 Schema）；`include`/`exclude` 输入框配合"弹窗编辑"按钮 `openRuleEditor`。
- 加载时机优化：源码中多处使用 `await nextTick(...)`（约 2969、3004 行）确保 DOM 就绪后再执行重逻辑，弹窗打开路径应用了同类异步编排以削峰卡顿。
## 后端设计
无后端逻辑变更。
## 实现记录
> 数据质量待核实：CSV 无 commit id，无法 `git show` 核对；以下基于当前 `authDrShare.vue` 源码现状推断。
- 规则弹窗（`openRuleEditor`）与 `nextTick` 编排为当前可见结构，卡顿优化应落在该弹窗的打开/数据填充时序上。
## 测试与验收
- 点击 include / exclude 的"弹窗编辑"，弹窗应秒开、无明显 1 秒等待。
- 回归：规则保存、正则校验、Schema 切换均正常。
## Review记录
## 参考资料
- 源码：`core/core-frontend/src/components/modify/authDrShare.vue`
