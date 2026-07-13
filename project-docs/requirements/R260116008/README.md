---
需求编号: R260116008
任务名称: 导出文件名加时间戳 + 导出界面显示参数筛选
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
# R260116008 - 导出文件名加时间戳 + 导出界面显示参数筛选
## 任务描述
（分支类型：feat 新功能）1、导出的文件名称在后面加上时间戳；2、在导出界面显示参数的筛选。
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
导出数据集时：（1）默认文件名追加纯数字时间戳（`name_yyyyMMddHHmmssSSS`），避免重名覆盖；（2）导出对话框新增"参数设置"表单项，展示当前数据集的全局预览参数（`variableName=defaultValue`），让用户确认导出所用筛选条件。与 R260116007 同 commit（`dataset/index.vue` 参数计算属性 + i18n 一并实现）。
涉及模块：
- 前端：数据集列表 `dataset/index.vue`（导出逻辑 + 对话框）、导出列表 `ExportExcel.vue`（文件名 tooltip）、国际化。
涉及原版文件：`core/core-frontend/src/views/visualized/data/dataset/index.vue`、`core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`、`core/core-frontend/src/locales/*`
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
  - `formatTimestampForExport(timestamp)` 生成纯数字时间戳；`exportDataset` 中 `exportForm.value.name = ${nodeInfo.name}_${currentTime}`。
  - 导出对话框新增 `<el-form-item label="参数设置">`，遍历 `globalPreviewParams` 展示参数名=默认值（无参数显示"无参数"）。
- `ExportExcel.vue`：导出文件名 `fileName` 包裹 `el-tooltip`，鼠标悬停显示完整文件名（避免长文件名截断看不到）。
- i18n：新增 `visualization.param_info` / `visualization.input_condition`（同 R260116007）。
---
## 后端设计
无后端逻辑变更。
---
## 实现记录
commit `72184aaaf`（与 R260116007 同 commit，"当数据集有参数设置时显示当前的参数设置的筛选条件"）：
- `core/core-frontend/src/views/visualized/data/dataset/index.vue`（CHG-FE-005）：
  - 新增 `formatTimestampForExport`；`exportDataset` 文件名追加时间戳；
  - 导出对话框新增"参数设置"表单项展示 `globalPreviewParams`。
- `core/core-frontend/src/views/visualized/data/dataset/ExportExcel.vue`（CHG-FE-005）：
  - 导出列表文件名 `fileName` 增加 `el-tooltip` 悬停显示完整名。
- `core/core-frontend/src/locales/*`（CHG-FE-META）：新增 `param_info` / `input_condition`。
源码核实：当前导出文件名已追加时间戳；导出对话框含"参数设置"展示区；ExportExcel 文件名有 tooltip。
---
## 测试与验收
- 单元测试：结果
- SIT（L2）：已完成（同步L2日期 20260305）
- UAT（L6）：已完成（2026/3/5 10:00）
---
## Review 记录
（Agent 无法生成评审记录，留空）
---
## 参考资料
- 腾讯文档：https://docs.qq.com/sheet/DZVJ3R1JIWEJsa2JB
