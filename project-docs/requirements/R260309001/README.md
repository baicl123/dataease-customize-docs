---
需求编号: R260309001
任务名称: 仪表板复制右键粘贴出现 undefined 修复
任务状态: 已投产
系统: BI
功能模块:
  - DataEase
任务分类: bug
优先级: 5
登记人: 董婉晴
登记日期: 2026/3/9 15:40
开发跟进人: 刘兴娟
测试跟进人: 刘兴娟
投产日期: 2026年4月9日
commit-id:
  - e168a462e
updated: 2026-07-13
关联Change:
  - CHG-FE-011
---
# R260309001 - 仪表板复制右键粘贴出现 undefined 修复
## 任务描述
仪表板数据复制有问题：鼠标键放上面直接右键复制不出现问题；如果先用左键点击再右键复制粘贴时出现 `undefined`。
## 背景
`common_table.ts` 的 `copyContent` 在右键事件触发时立即读取 `cell.getMeta().valueField` 与交互状态，但此时选中状态尚未就绪（左键点击后状态变更异步），导致 `valueField` 为空、`cellMeta.id` 与选中态不匹配，复制内容取到 `undefined`。
## 目标
修复"先左键点击再右键复制"场景下复制内容为 `undefined` 的问题，统一取值时机并兼容空值。
## 设计方案
在 `copyContent` 开头增加 `if (!cell) return` 防护；将取值逻辑包入 `setTimeout(…, 0)`，延迟到交互状态就绪后重新获取 `valueField`/`selectState`；单元格取值时兼容 `cellMeta.value` 为空则回退取 `cellMeta.data[valueField]`。
## 数据库设计
无数据库结构变更。
## API设计
无新增或变更的 HTTP 接口。
## 前端设计
文件：`core/core-frontend/src/views/chart/components/js/panel/common/common_table.ts`（CHG-FE-011）
- `copyContent`：函数体开头 `if (!cell) return`。
- 用 `setTimeout(() => { const valueField = cellMeta.valueField; const selectState = s2Instance.interaction.getState(); … }, 0)` 包裹原逻辑。
- 多选/单格命中判断改用 `cellMeta.id === curCell.id`；单格取值 `const val = cellMeta.value ?? (valueField ? cellMeta.data?.[valueField] : undefined)`，避免 `undefined`。
- 单元格分支条件 `if (cellMeta?.data && valueField)`。
## 后端设计
无后端逻辑变更。
## 实现记录
> 以下基于 `git show e168a462e`（commit message：修复仪表板复制右键 undefined，作者 lxj，2026-03-12）的真实改动：
- `copyContent` 增加 `cell` 空判断；整体逻辑移入 `setTimeout(…,0)`，延迟获取最新 `valueField`/`selectState`；取值兼容空值回退到 `cellMeta.data`。
## 测试与验收
- 直接右键复制：内容正常。
- 先左键点击再右键复制粘贴：内容为正确单元格值，不再 `undefined`。
- 回归：表格多选复制、单元格复制正常。
## Review 记录
（待补充，本需求不单独生成 review.md）
## 参考资料
- 腾讯文档：[数据查询系统-事项跟踪 / todo](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 源码：`core/core-frontend/src/views/chart/components/js/panel/common/common_table.ts`
