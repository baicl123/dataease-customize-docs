---
需求编号: R260116007
任务名称: 数据集有参数设置时显示当前参数筛选条件
任务状态: 已投产
系统: BI
功能模块:
  - 数据集
任务分类: 可用性优化
优先级: 5
登记人: 罗春
登记日期: 2026/1/16 11:52
开发跟进人: 刘兴娟
测试跟进人: 董婉晴
commit-id:
  - 72184aaaf
投产日期: 2026年4月9日
updated: 2026-07-10
关联Change:
  - CHG-FE-005
  - CHG-FE-META
---
# R260116007 - 数据集有参数设置时显示当前参数筛选条件
## 任务描述
（分支类型：feat 新功能）当数据集有参数设置时，在红框处显示当前的参数设置的筛选条件。
---
## 背景
> **说明（Agent）**：本章节由人工编写，用于描述业务背景、问题及建设原因。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 目标
> **说明（Agent）**：本章节由人工编写，用于描述目标。Agent 仅读取，不生成、不修改此章节内容。
（待人工补充）
---
## 设计方案
在数据集预览页的标签栏旁，新增"参数设置"内联展示区，列出当前数据集在"全局预览时生效"的参数（即 `defaultValueScope != 'EDIT'` 且有默认值的变量），前 6 个直接展示、超过 6 个以 tooltip 展开。使查看者直观看到该数据集当前的参数筛选条件。
涉及模块：
- 前端：数据集列表 `dataset/index.vue`、国际化 `locales/*`、导出列表 `ExportExcel.vue`（同 commit 另一需求 R260116008 复用）。
涉及原版文件：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-frontend/src/locales/{zh-CN,en,en-US,tw}.ts`
---
## 数据库设计
无数据库结构变更。
---
## API设计
无新增/修改后端 API。
。
---
## 前端设计
- `dataset/index.vue`：
  - 新增计算属性 `globalPreviewParams`：过滤 `drawState.variables` 中 `defaultValueScope !== 'EDIT' && defaultValue` 的参数；`displayParams`（前 6）、`remainingParams`、`hasRemainingParams`。
  - 标签栏旁新增"参数设置"内联区：直接展示前 6 个参数（`variableName=defaultValue`），超过 6 个用 tooltip 展开剩余。
  - `parseVariable` 始终更新 `drawState.variables`，保证参数信息正确显示。
- i18n：新增 `visualization.param_info`（参数设置）、`visualization.input_condition`（输入条件）多语言键。
---
## 后端设计
无后端逻辑变更。
---
## 实现记录
commit `72184aaaf`（"当数据集有参数设置时显示当前的参数设置的筛选条件"，与 R260116008 同 commit）：
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）：
  - 新增 `globalPreviewParams` / `displayParams` / `remainingParams` / `hasRemainingParams` 计算属性；
  - 标签栏旁渲染参数设置内联展示区（前 6 + tooltip 展开剩余）；
  - `parseVariable` 始终更新 `drawState.variables`。
- `core/core-frontend/src/locales/{zh-CN,en,en-US,tw}.ts`（CHG-FE-META）：新增 `visualization.param_info` / `visualization.input_condition`。
源码核实：当前 `dataset/index.vue` 在预览标签栏旁已渲染参数设置内联区；i18n 含 `param_info`。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260305）
- UAT（L6）：已完成（2026/3/5 9:00）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
