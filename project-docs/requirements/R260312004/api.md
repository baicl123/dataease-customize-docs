# R260312004 API 设计

> 修复繁体语言下全选显示为 el.selectall（commit `b9c75678`）

## 接口变更说明

本需求为**纯前端国际化**修复，未新增或变更任何后端接口。

### 相关前端逻辑

- 文件：`core/core-frontend/src/store/modules/locale.ts`
- 改动：构造 `twLocale`，基于原繁体语言包 `tw` 覆盖 `el.colorpicker.selectAll = '全選'`；将 `elLocaleMap.tw` 由直接引用 `tw` 改为引用 `twLocale`。

### 受影响组件

- element-plus 颜色选择器的「全选」按钮，在繁体（tw）语言下正确显示「全選」而非 key 串 `el.selectall`。

