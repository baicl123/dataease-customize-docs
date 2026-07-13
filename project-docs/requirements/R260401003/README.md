---
需求编号: R260401003
任务名称: Excel 导入数据开始行必须大于标题结束行
任务状态: 已投产
系统: BI
功能模块:
  - 数据源
任务分类: bug
优先级: 5
登记人: 罗春
登记日期: 2026-04-01
开发跟进人: 陈泽林
测试跟进人: 董婉晴
commit-id:
  - ac65ca4f
投产日期: 2026-04-09
updated: 2026-07-13
关联Change:
  - CHG-FE-007
---
# R260401003 - Excel 导入数据开始行必须大于标题结束行
## 任务描述
来自腾讯文档的任务描述（原文）：
> 数据开始行应比标题结束行大
补充理解：在 Excel / CSV 数据源的字段配置页（`ExcelDetail.vue`）设置“表头范围”（标题结束行 `headerEndRow`、数据开始行 `dataStartRow`）时，原实现会在用户输入后**自动纠正**——若 `dataStartRow <= headerEndRow` 就强制把 `dataStartRow` 设为 `headerEndRow + 1`，静默覆盖用户意图，造成困惑。改为不再自动纠正，而是由前端实时计算错误提示，引导用户自行修正。
- 腾讯文档行：[todo sheet](https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB)
- 分支类型：fix：bug修复
---
## 背景
> **说明（Agent）**：以下基于代码分析与 CSV 描述推断，供参考。
Excel 导入需要用户指定标题结束行与数据开始行。两者必须保持 `dataStartRow > headerEndRow` 的约束。原实现在 `handleHeaderRangeInput` 中自动把数据开始行往后挪，用户明明输入了某个值却被悄悄改成别的值，且未给出任何提示，体验差且易误以为配置成功。
---
## 目标
- 移除对用户输入的静默自动纠正；
- 当 `dataStartRow <= headerEndRow` 时，在页面以红色文字实时展示错误提示，由用户主动修正；
- 保持表头范围的其他既有行为（如脏标记 `headerRangeDirtyState`、同步 `sheetObj`）不变。
---
## 设计方案
- 前端 `ExcelDetail.vue`：
  - 删除 `handleHeaderRangeInput` 中对 `dataStartRow` 的自动纠正分支；
  - 新增 `computed currentHeaderRangeError`，调用 `getHeaderRangeErrorMessage(sheet)` 计算错误文案（仅当 `dataStartRow <= headerEndRow` 时非空）；
  - 模板在表头范围区域下方新增 `<div v-if="currentHeaderRangeError" class="header-range-error">` 展示红色提示；
  - 新增 `.header-range-error` 样式（红色 #f53f3f，12px）。
- 涉及原版文件：`core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`（既有文件）
---
## 数据库设计
无数据库变更。纯前端交互修正。
---
## API设计
无新增或变更接口。
---
## 前端设计
- `ExcelDetail.vue`
  - `currentHeaderRangeError`（computed）：取当前 sheet，调 `getHeaderRangeErrorMessage` 返回错误文案，否则空串；
  - 模板（约 1767 行附近）新增错误提示块，位于重复字段警告 `sheet-warning-banner` 之前；
  - 样式 `.header-range-error`（margin/color/font-size/line-height）新增；
  - `handleHeaderRangeInput` 仅做 `normalizeHeaderRangeValue` + 同步 `sheetObj` + 置脏标记，不再改 `dataStartRow`。
---
## 后端设计
无后端改动。
---
## 实现记录
commit `ac65ca4f`（数据开始行应比标题结束行大，作者 czl，+14/-7 行）：
- `core/core-frontend/src/views/visualized/data/datasource/form/ExcelDetail.vue`
  - 新增 `currentHeaderRangeError` computed（约 320 行）；
  - `handleHeaderRangeInput` 删除两处 `dataStartRow` 自动纠正逻辑（约 545 行）；
  - 模板新增 `.header-range-error` 提示块（约 1770 行）；
  - `<style>` 新增 `.header-range-error` 样式（约 2133 行）。
---
## 测试与验收
- 单元测试：未记录
- SIT（L2）：同步 L2 日期 20260401
- UAT（L6）：已完成
- 验收要点：手动将“数据开始行”设为 ≤“标题结束行”，页面出现红色错误提示且数据开始行不被自动改写；改正后提示消失，可继续保存。
---
## Review 记录
- 评审记录：（Agent 无法生成，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
- 关联 Change：CHG-FE-007（ExcelDetail.vue）
---
